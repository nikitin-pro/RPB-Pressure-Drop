"""Individual source-model evaluation, checkpoints and Y_ext construction."""
import hashlib
import json
import os
import re
import time
import warnings

import numpy as np
import pandas as pd

import config
from .console import ConsoleStep
from .design_space_utils import (generate_design_space, compressibility_correct,
                                 evaluate_model_claim)
from .safety_floors import safe_kwargs

CHECKPOINT_DIR = os.path.join(config.REPORTS_DIR, 'model_checkpoints')
STATE_DIR = os.path.join(config.REPORTS_DIR, 'pipeline_state')
MANIFEST = os.path.join(CHECKPOINT_DIR, 'manifest.json')
META_CSV = os.path.join(config.REPORTS_DIR, 'model_evaluation_checkpoint.csv')


def discover_pressure_models():
    from . import models_pressureDrop as mod
    import inspect
    found = {}
    for name, obj in vars(mod).items():
        if inspect.isfunction(obj) and obj.__module__ == mod.__name__:
            found[name] = obj
    return found


def build_model_registry(models=None):
    available = discover_pressure_models()
    models = config.src_models if models is None else models
    registry = {}
    errors = {}
    for m in models:
        name = m['name']
        if m.get('physics', 'pressure') != 'pressure':
            raise ValueError(f'This build supports pressure only, got {m}')
        if name not in available:
            errors[name] = 'function not found'
        else:
            registry[name] = available[name]
    if errors and len(errors) == len(models):
        raise AttributeError(f'No pressure models resolved: {errors}')
    return registry, errors


def _paths():
    os.makedirs(CHECKPOINT_DIR, exist_ok=True)
    os.makedirs(STATE_DIR, exist_ok=True)
    os.makedirs(os.path.join('data', 'csv'), exist_ok=True)


def _manifest(n_raw, n_cons):
    import hashlib
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    fingerprints = {}
    for rel in ('config.py', 'src/design_space_utils.py',
                'src/models_pressureDrop.py'):
        with open(os.path.join(root, rel), 'rb') as f:
            fingerprints[rel] = hashlib.sha256(f.read()).hexdigest()
    return {'schema': config.CHECKPOINT_SCHEMA, 'n_raw': int(n_raw),
            'n_cons': int(n_cons), 'sobol_seed': config.SOBOL_SEED,
            'sobol_exponent': int(np.log2(n_raw)),
            'input_names': [p['name'] for p in config.input_params],
            'fingerprints': fingerprints}


def _valid_manifest(manifest, expected):
    if not os.path.exists(MANIFEST):
        return False
    try:
        with open(MANIFEST, encoding='utf-8') as f:
            old = json.load(f)
        return all(old.get(k) == v for k, v in expected.items())
    except Exception:
        return False


def _ordered_models(models):
    """Year ascending, then name; IDs stay stable across runs and reports."""
    from .cross_validation import year_from_name
    return sorted(models, key=lambda m: (year_from_name(m['name']), m['name']))


def _migrate_checkpoint_ids(models):
    """Rename legacy registration-order checkpoint files to year-order IDs.

    Two-phase rename avoids collisions when model IDs are permuted. Existing
    target files win; stale duplicates are left untouched.
    """
    if not os.path.isdir(CHECKPOINT_DIR):
        return
    wanted = {m['name']: f'model_{i:03d}'
              for i, m in enumerate(models, 1)}
    found = {}
    for fname in os.listdir(CHECKPOINT_DIR):
        match = re.fullmatch(r'(model_\d+)_(.+)\.npz', fname)
        if match and match.group(2) in wanted:
            found.setdefault(match.group(2), []).append(fname)
    moves = []
    for name, files in found.items():
        target = f'{wanted[name]}_{name}.npz'
        if target in files:
            continue
        source = sorted(files)[0]
        temporary = f'.migrate_{wanted[name]}_{name}.tmp'
        moves.append((source, temporary, target))
    for source, temporary, _ in moves:
        os.replace(os.path.join(CHECKPOINT_DIR, source),
                   os.path.join(CHECKPOINT_DIR, temporary))
    for _, temporary, target in moves:
        os.replace(os.path.join(CHECKPOINT_DIR, temporary),
                   os.path.join(CHECKPOINT_DIR, target))


def evaluate_one(name, func, data_map, is_valid, row_slice=None):
    started = time.time()
    try:
        if row_slice is not None:
            dm = {k: (np.asarray(v)[row_slice] if isinstance(v, np.ndarray) and
                      len(v) == len(is_valid) else v)
                  for k, v in data_map.items()}
            valid_part = is_valid[row_slice]
        else:
            dm, valid_part = data_map, is_valid
        kwargs = safe_kwargs(dm)
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', RuntimeWarning)
            result = func(**kwargs)
        raw = np.asarray(result['ΔP'], dtype=float)
        expected = len(valid_part)
        if raw.shape != (expected,):
            raise ValueError(f'ΔP shape {raw.shape}, expected {(expected,)}')
        scope = np.asarray(result.get('__scope__', np.isfinite(raw)), dtype=bool)
        if scope.shape != raw.shape:
            raise ValueError(f'__scope__ shape {scope.shape}, expected {raw.shape}')
        y = compressibility_correct(raw)
        y = np.where(np.isfinite(y) & valid_part, y, np.nan)
        scope = scope & valid_part
        return {'name': name, 'ok': True, 'y': y, 'scope': scope,
                'error': '', 'runtime_s': time.time() - started,
                'n_finite': int(np.isfinite(y).sum()),
                'n_scope': int(scope.sum())}
    except Exception as exc:
        return {'name': name, 'ok': False, 'y': None, 'scope': None,
                'error': f'{type(exc).__name__}: {exc}',
                'runtime_s': time.time() - started, 'n_finite': 0,
                'n_scope': 0}


def _load_manifest():
    if not os.path.exists(MANIFEST):
        return None
    try:
        with open(MANIFEST, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return None


def _compatible_prefix(old, expected):
    """True when old Sobol rows are a strict prefix of the requested space."""
    if not old:
        return False
    for key in ('schema', 'sobol_seed', 'input_names', 'fingerprints'):
        if old.get(key) != expected.get(key):
            return False
    n_old, n_new = int(old.get('n_raw', 0)), int(expected['n_raw'])
    return n_old < n_new and n_new % n_old == 0 and n_new >= 2*n_old


def run(report=None, resume=True):
    _paths()
    X, data_map, is_valid = generate_design_space(config.SOBOL_EXPONENT)
    n_raw, n_cons = len(X), int(is_valid.sum())
    manifest = _manifest(n_raw, n_cons)
    old_manifest = _load_manifest() if resume else None
    exact = _valid_manifest(old_manifest, manifest)
    prefix_n = int(old_manifest['n_raw']) if _compatible_prefix(old_manifest, manifest) else None
    if not exact and prefix_n is None:
        for f in os.listdir(CHECKPOINT_DIR):
            path = os.path.join(CHECKPOINT_DIR, f)
            if os.path.isfile(path):
                os.remove(path)
    with open(MANIFEST, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2)

    registry, resolve_errors = build_model_registry()
    models = [m for m in config.src_models if m['name'] in registry]
    models = _ordered_models(models)
    _migrate_checkpoint_ids(models)
    rows = []
    Y = {}
    scopes = {}
    for idx, m in enumerate(models, 1):
        name = m['name']
        mid = f'model_{idx:03d}'
        path = os.path.join(CHECKPOINT_DIR, f'{mid}_{name}.npz')
        y = None
        scope = None
        if (exact or prefix_n is not None) and os.path.exists(path):
            z = np.load(path, allow_pickle=False)
            old_y = z['dp']
            old_scope = z['scope'] if 'scope' in z else np.isfinite(old_y)
            row = json.loads(str(z['metadata']))
            if exact and len(old_y) == n_raw:
                y, scope = old_y, old_scope
            elif prefix_n and len(old_y) == prefix_n:
                print(f'[{idx}/{len(models)}] {name}: new rows '
                      f'{prefix_n}..{n_raw}', flush=True)
                res = evaluate_one(name, registry[name], data_map, is_valid,
                                   row_slice=slice(prefix_n, n_raw))
                if res['y'] is None:
                    y = np.full(n_raw, np.nan)
                    new_scope = np.zeros(n_raw-prefix_n, bool)
                    row.update({'ok': False, 'error': res['error']})
                else:
                    y = np.concatenate([old_y, res['y']])
                    new_scope = res['scope']
                    row.update({'ok': res['ok'] or row.get('ok', False),
                                'error': res['error'],
                                'runtime_s': row.get('runtime_s', 0)+res['runtime_s'],
                                'n_finite': int(np.isfinite(y).sum())})
                scope = np.concatenate([old_scope, new_scope])
                row['n_scope'] = int(scope.sum())
                np.savez_compressed(path, dp=y, scope=scope,
                                    metadata=json.dumps(row))
            else:
                old_y = None
            row.update({'model_id': mid, 'name': name})
        if y is None:
            print(f'[{idx}/{len(models)}] {name}', flush=True)
            res = evaluate_one(name, registry[name], data_map, is_valid)
            row = {'model_id': mid, 'name': name, 'ok': res['ok'],
                   'error': res['error'], 'runtime_s': res['runtime_s'],
                   'n_finite': res['n_finite'], 'n_scope': res['n_scope']}
            y = res['y']
            scope = res['scope']
            np.savez_compressed(path, dp=np.asarray([] if y is None else y),
                                scope=np.asarray([] if scope is None else scope),
                                metadata=json.dumps(row))
        if scope is None or len(scope) != n_raw:
            scope = np.zeros(n_raw, bool)
        if y is not None and len(y) == n_raw:
            # Recompute from the loaded arrays; cached metadata may predate
            # prefix extension or use a different counting convention.
            row['n_finite'] = int(np.isfinite(y).sum())
            row['n_scope'] = int(scope.sum())
            Y[f'{mid}__ΔP'] = y
        scopes[mid] = scope
        rows.append(row)
        y = None
        scope = None

    meta = pd.DataFrame(rows)
    meta.to_csv(META_CSV, index=False)
    meta.to_csv(os.path.join('data', 'csv', 'model_metadata.csv'), index=False)
    Y_ext = pd.DataFrame(Y, index=X.index)

    metadata = []
    claimed = {}
    for row in rows:
        mid = row['model_id']
        metadata.append({'model_id': mid, 'model': row['name'],
                         'trio_id': mid, 'p_model': row['name'],
                         'h_model': '', 'm_model': ''})
        claimed[mid] = scopes.get(mid, np.zeros(n_raw, bool))

    index_rows = [{'MODEL ID': r['model_id'], 'MODEL': r['name'],
                   'FINITE POINTS': r.get('n_finite', 0),
                   'STATUS': 'ok' if r.get('ok', False) else r.get('error', 'FAIL')}
                  for r in rows]
    pd.DataFrame(index_rows).to_csv(os.path.join('data', 'model_index.csv'), index=False)

    if report is not None:
        report.writeln(f'## 1. Dataset Generation — Sobol m={config.SOBOL_EXPONENT}\n')
        report.writeln(f'- Sampled Sobol points: **{n_raw}** ($m={config.SOBOL_EXPONENT}$, seed {config.SOBOL_SEED}).')
        report.writeln(f'- Considered space $|\\mathcal I|_\\mathrm{{cons}}$ after '
                       f'$D,L,D_p$ manufacturability bounds: **{n_cons}** '
                       f'({100*n_cons/n_raw:.1f}%).')
        _b = config.GEOMETRIC_BOUNDS
        report.writeln('- Bounds: $D=[{g}, {h}]$ m, $L=[{i}, {j}]$ m, '
                       '$D_p=[{k}, {l}]$ mm; sampled ratios remain $L/D$ and $D_p/D$.'.format(
                           g=_b['D'][0], h=_b['D'][1], i=_b['L'][0], j=_b['L'][1],
                           k=1000*_b['D_p'][0], l=1000*_b['D_p'][1]))
        report.writeln(f'- Reference gas: $\\rho={config.RHO_REF}$ kg/m³, '
                       f'$\\mu={config.MU_REF}$ Pa·s.')
        report.writeln('- Legacy-only arguments fixed to dry defaults: '
                       '$\\varepsilon_L=U_L=R_{L/G}=0$, water at 25 °C, '
                       f'$\\sigma_p={config.DRY_SURFACE_TENSION}$ N/m. '
                       'These are call compatibility defaults, not sampled dimensions.')
        report.writeln('- Predicted $\\Delta P$ includes the isothermal '
                       'compressible-flow correction; measured data are not corrected again.')
        report.writeln(f'- Registered/evaluated source models: **{len(models)}**; '
                       f'unresolved: **{len(resolve_errors)}**.\n')
        report.writeln('| ID | Model | Finite points | Finite coverage | '
                       'Claimed in-scope points | In-scope coverage | Status |')
        report.writeln('|---|---|---:|---:|---:|---:|---|')
        for r in rows:
            nfin = int(r.get('n_finite', 0) or 0)
            nscope = int(r.get('n_scope', 0) or 0)
            status = 'ok' if r.get('ok') else str(r.get('error', 'FAIL')).replace('|', '/')
            report.writeln(f"| {r['model_id']} | {r['name']} | {nfin} | "
                           f"{100*nfin/max(n_cons,1):.2f}% | {nscope} | "
                           f"{100*nscope/max(n_cons,1):.2f}% | {status} |")
        report.writeln('\n*Finite points*: considered points with a numerical '
                       'prediction. *Claimed in-scope points*: points where the '
                       'model asserts validity, including non-finite predictions; '
                       'this is the denominator used in §2.5. IDs are assigned '
                       'by model year ascending.\n')

    marker = os.path.join(STATE_DIR, '.section1_complete')
    with open(marker, 'w') as f:
        f.write(config.CHECKPOINT_SCHEMA)

    return {'X': X, 'data_map': data_map, 'is_valid': is_valid,
            'Y_ext': Y_ext, 'model_metadata': metadata,
            'trio_metadata': metadata, 'model_claimed_validity': claimed,
            'model_scope': claimed, 'trio_claimed_validity': claimed}


def reconstruct_from_checkpoint(report=None):
    return run(report=report, resume=True)
