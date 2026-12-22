"""Local pressure-model sandbox: direct dry-point checks and carve reports.

Run from any directory:
  python model_sandbox/check.py --probe-only --models ergun1952
  cd model_sandbox && python check.py --models ergun1952,carman1937
"""
import argparse
import json
import os
import sys
import time
import traceback
from pathlib import Path

import numpy as np
import pandas as pd

SANDBOX = Path(__file__).resolve().parent
ROOT = SANDBOX.parent
for p in (str(ROOT), str(SANDBOX)):
    if p not in sys.path:
        sys.path.insert(0, p)

import config
from src.dataset_generation import build_model_registry
from src.design_space_utils import generate_design_space, evaluate_model_claim

REPORT_DIR = SANDBOX / 'batch_reports'
REPORT_DIR.mkdir(exist_ok=True)


def _probe_X(seed=20260108, n=126):
    """Small deterministic space-filling probe; no wet solver involved."""
    from scipy.stats import qmc
    sampler = qmc.Sobol(6, scramble=True, seed=seed)
    m = int(np.ceil(np.log2(n)))
    s = sampler.random_base2(m=m)[:n]
    from src.design_space_utils import expand_design, dry_context
    X, geo = expand_design(s)
    return X, dry_context(X), geo


def run_one(name, func, probe_only=False, slice_seed=None, m=16):
    started = time.time()
    seed = 20260108 if slice_seed in (None, '0', 0) else (
        int(slice_seed) if str(slice_seed) != 'random' else int(time.time()))
    X, dm, geo = _probe_X(seed)
    y = func(**dm)
    dp = np.asarray(y['ΔP'], float)
    finite = np.isfinite(dp) & geo
    viol = finite & (dp < -config.HARD_DP_TOL_PA)
    n_test = int(finite.sum())
    verdict = 'INCONCLUSIVE' if n_test < 25 else (
        'REJECT' if viol.sum()/n_test > 0.10 else 'PASS')

    safe = name
    csv_path = REPORT_DIR / f'{safe}_pressure.csv'
    out = X.copy()
    out['claimed'] = finite
    out['ΔP_raw'] = dp
    out['hard_violation'] = viol
    out.to_csv(csv_path, index=False)

    md = [f'# {name} — pressure sandbox\n',
          f'**Verdict: {verdict}**', '',
          f'- Probe points: {len(X)}; geo-valid: {int(geo.sum())}; '
          f'claimed/finite in geo: {n_test}.',
          f'- Negative-pressure violations (< -0.1 Pa): {int(viol.sum())}'
          + (f' ({100*viol.sum()/n_test:.1f}%).' if n_test else '.'),
          f'- Seed: {seed}; runtime: {time.time()-started:.2f} s.',
          '- Direct correlation evaluation only: no wet solver, heat/mass '
          'partners, consensus, experimental support or NN stage.', '']
    if n_test:
        md += [f'- ΔP q05/median/q95: '
               f'{np.nanquantile(dp[finite], [.05,.5,.95])} Pa.', '']
    if verdict == 'INCONCLUSIVE':
        md += ['Too few testable points (<25): narrow or incompatible claim. '
               'Use `--m 16` for a higher-resolution coverage probe.', '']
    md += ['## Next actions', '',
           '- Review source validity translation if expected coverage is missing.',
           '- Use `--m 16` to estimate claimed coverage over a larger Sobol sample.',
           '- `--carve NAME` inspects failures clustered by sampled input features.', '']
    (REPORT_DIR / f'{safe}_pressure.md').write_text('\n'.join(md), encoding='utf-8')

    coverage = None
    if not probe_only:
        X2, dm2, geo2 = generate_design_space(m)
        claim = evaluate_model_claim(func, dm2, len(X2))
        denom = max(int(geo2.sum()), 1)
        coverage = 100*int((claim & geo2).sum())/denom
        with open(REPORT_DIR / f'{safe}_coverage.json', 'w') as f:
            json.dump({'m': m, 'n_geo': int(geo2.sum()),
                       'n_claim_geo': int((claim & geo2).sum()),
                       'coverage_pct': coverage}, f, indent=2)
    return {'name': name, 'ok': True, 'verdict': verdict,
            'n_test': n_test, 'violations': int(viol.sum()),
            'coverage_pct': coverage, 'error': '',
            'report': str(REPORT_DIR / f'{safe}_pressure.md')}


def carve(name, n_refine=300):
    path = REPORT_DIR / f'{name}_pressure.csv'
    if not path.exists():
        print(f'No probe dump for {name}; run --probe-only --models {name} first.')
        return
    df = pd.read_csv(path)
    bad = df['claimed'].fillna(False) & df['hard_violation'].fillna(False)
    good = df['claimed'].fillna(False) & ~bad
    lines = [f'# Carve exploration — {name}\n',
             'This is an exploratory threshold scan on the pinned direct dry probe. '
             'Unlike the former wet-solver carve loop, it cannot test in-solve drift.', '']
    if bad.sum() < 5 or good.sum() < 5:
        lines += [f'Insufficient populations: bad={bad.sum()}, good={good.sum()}; '
                  'review the correlation or use a larger probe.']
    else:
        candidates = []
        for col in [p['name'] for p in config.input_params]:
            x = df[col].to_numpy()
            for thr in np.unique(np.quantile(x[good | bad], np.linspace(.1, .9, 17))):
                for direction in ('<=', '>'):
                    region = x <= thr if direction == '<=' else x > thr
                    keep_bad = (region & bad).sum()
                    keep_good = (region & good).sum()
                    outside_bad = (~region & bad).sum()
                    if keep_bad and keep_good >= 5 and outside_bad >= 3:
                        candidates.append((keep_bad/max(bad.sum(), 1),
                                           keep_good/max(good.sum(), 1), col,
                                           direction, thr))
        candidates.sort(reverse=True)
        if not candidates:
            lines.append('No supported clustered boundary found; do not carve on this sample.')
        else:
            lines += ['| Feature | Region | Captured bad | Retained good |',
                      '|---|---|---:|---:|']
            for capture, retain, col, direction, thr in candidates[:10]:
                lines.append(f'| {col} | {direction} {thr:.6g} | '
                             f'{capture:.0%} | {retain:.0%} |')
            lines += ['', 'Apply a suggested bound only after checking it against '
                      'the original publication and a fresh-seed probe.']
    out = REPORT_DIR / f'{name}_pressure_carve.md'
    out.write_text('\n'.join(lines), encoding='utf-8')
    print(f'wrote {out}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--models', default='')
    ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--probe-only', action='store_true')
    ap.add_argument('--slice-seed', default='0')
    ap.add_argument('--carve', default='')
    ap.add_argument('--n-refine', type=int, default=300)
    ap.add_argument('--m', type=int, default=0)
    ap.add_argument('--no-auto-loop', action='store_true')
    ap.add_argument('--physics', default='pressure')
    ap.add_argument('--workers', type=int, default=1,
                    help='accepted for CLI compatibility; checks run sequentially')
    args = ap.parse_args()
    if args.physics != 'pressure':
        raise SystemExit('Only --physics pressure exists in this dry build.')
    registry, errors = build_model_registry()
    names = list(registry)
    if args.models:
        wanted = [s.strip() for s in args.models.split(',') if s.strip()]
        unknown = [n for n in wanted if n not in registry]
        if unknown:
            raise SystemExit(f'Unknown models {unknown}; use config names')
        names = wanted
    if args.limit:
        names = names[:args.limit]
    if args.carve:
        for name in args.carve.split(','):
            carve(name.strip(), args.n_refine)
        return
    failures = 0
    for i, name in enumerate(names, 1):
        print(f'[{i}/{len(names)}] {name}', flush=True)
        try:
            r = run_one(name, registry[name], args.probe_only, args.slice_seed,
                        args.m or 16)
            print(f"  {r['verdict']}: n={r['n_test']}, "
                  f"viol={r['violations']}, coverage={r['coverage_pct']}")
        except Exception as exc:
            failures += 1
            msg = traceback.format_exc()
            (REPORT_DIR / f'{name}_pressure.md').write_text(
                f'# FAIL — {name}\n\n```\n{msg}\n```', encoding='utf-8')
            print(f'  FAIL: {type(exc).__name__}: {exc}')
    print(f'Done: {len(names)} model(s), {failures} failure(s). Reports → {REPORT_DIR}')


if __name__ == '__main__':
    main()
