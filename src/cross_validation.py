"""Physics checks, global model evidence and champion selection for ΔP."""
import os

import matplotlib
matplotlib.use('Agg', force=True)
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import rankdata
from sklearn.neighbors import BallTree

import config
from .console import ConsoleStep

OUT = 'ΔP'
_a_rule_diag = {}


def weighted_median_value(values, weights):
    """Scalar weighted median; returns NaN without positive finite weight."""
    values = np.asarray(values, float)
    weights = np.asarray(weights, float)
    ok = np.isfinite(values) & np.isfinite(weights) & (weights > 0)
    if not ok.any():
        return np.nan
    y, w = values[ok], weights[ok]
    order = np.argsort(y)
    y, w = y[order], w[order]
    return float(y[np.searchsorted(np.cumsum(w), 0.5*w.sum())])


DISPLAY_NAMES = {'D': '$D$', 'L': '$L$', 'D_p': '$D_p$', 'phi_s': '$\\phi_s$',
                 'ε': '$\\varepsilon$', 'U_s_G_in': '$U_s$'}


def coverage_scores(V_phys, scope, geo):
    """Fraction of in-scope considered points passing the validity gate."""
    V_phys = np.asarray(V_phys, float)
    scope = np.asarray(scope, bool) & np.asarray(geo, bool)[:, None]
    scores = np.ones(V_phys.shape[1])
    n_scope = scope.sum(axis=0)
    n_bad = np.zeros(V_phys.shape[1], int)
    for j in range(V_phys.shape[1]):
        rows = scope[:, j]
        if not rows.any():
            continue
        v = V_phys[rows, j]
        # In-scope non-finite predictions are failures, not abstentions.
        bad = ~np.isfinite(v) | (v < config.VALIDITY_THRESHOLD)
        n_bad[j] = int(bad.sum())
        scores[j] = 1.0 - n_bad[j]/int(rows.sum())
    return scores, n_scope, n_bad


def exp_design_coverage(X_design, X_exp, nbins):
    """Share of equal-population design-space cells (nbins per input) holding
    at least one experimental row."""
    X_design, X_exp = np.asarray(X_design, float), np.asarray(X_exp, float)
    n_cells = nbins ** X_design.shape[1]
    if len(X_exp) == 0 or len(X_design) == 0 or n_cells <= 1:
        return 0.0
    cell = np.zeros(len(X_exp), int)
    for j in range(X_design.shape[1]):
        edges = np.quantile(X_design[:, j], np.linspace(0, 1, nbins+1)[1:-1])
        idx = np.searchsorted(edges, X_exp[:, j], side='right')
        cell = cell*nbins + np.clip(idx, 0, nbins-1)
    return len(np.unique(cell))/n_cells


def unvalidated_v_exp(scored, coverage):
    """v_exp prior for models without scored experimental evidence."""
    scored = np.asarray(scored, float)
    if len(scored) and coverage >= config.V_EXP_PRIOR_MIN_COVERAGE:
        return float(np.median(scored))
    return config.UNVALIDATED_V_EXP


def experimental_accuracy_scores(exp, ids, names, coverage=0.0):
    """Weighted median accuracy of each correlation at independent data rows.

    Rows outside the model's claimed scope are not evaluated. In-scope
    non-finite predictions receive q=0; finite predictions receive 1-delta,
    which can be negative for errors above 100%. Models without a finite
    score take the prior from unvalidated_v_exp(scored, coverage).
    """
    from .dataset_generation import build_model_registry
    from .design_space_utils import dry_context, compressibility_correct
    from .experimental_data import leakage_excluded_dataset_mask
    from .safety_floors import safe_kwargs

    m = len(ids)
    scores = np.full(m, np.nan)
    n_fac = len(exp.facility_ids) if exp is not None else 0
    n_ds = len(exp.datasets) if exp is not None else 0
    fac_q = np.full((m, n_fac), np.nan) if n_fac else np.full((m, 0), np.nan)
    fac_qx = np.full((m, n_fac), np.nan) if n_fac else np.full((m, 0), np.nan)
    fac_q_excl = np.zeros((m, n_fac), bool) if n_fac else np.zeros((m, 0), bool)
    fac_n = np.zeros((m, n_fac), int) if n_fac else np.zeros((m, 0), int)
    fac_nx = np.zeros((m, n_fac), int) if n_fac else np.zeros((m, 0), int)
    ds_q = np.full((m, n_ds), np.nan) if n_ds else np.full((m, 0), np.nan)
    ds_qx = np.full((m, n_ds), np.nan) if n_ds else np.full((m, 0), np.nan)
    ds_q_excl = np.zeros((m, n_ds), bool) if n_ds else np.zeros((m, 0), bool)
    ds_n = np.zeros((m, n_ds), int) if n_ds else np.zeros((m, 0), int)
    ds_n_excl = np.zeros((m, n_ds), int) if n_ds else np.zeros((m, 0), int)
    scored, diagnostics = [], []
    if exp is None or not len(exp.datasets) or not len(exp.X):
        scores[:] = unvalidated_v_exp(scored, coverage)
        return {'scores': scores, 'diagnostics': diagnostics}
    registry, _ = build_model_registry()
    ds_idx = exp.ds_idx
    n_by_dataset = np.bincount(ds_idx, minlength=len(exp.datasets))
    row_w = exp.support_weights[ds_idx] / np.maximum(n_by_dataset[ds_idx], 1)
    Xdf = pd.DataFrame(exp.X, columns=[p['name'] for p in config.input_params])
    dm = dry_context(Xdf)
    y = exp.Y[:, 0]
    denom = np.maximum(np.abs(y), config.S_MIN_FLOORS[OUT])

    for j, mid in enumerate(ids):
        name = names[mid]
        excluded = leakage_excluded_dataset_mask(
            exp.datasets, [name+'pressure'])[ds_idx]
        active = ~excluded & np.isfinite(y)
        row = {'model_id': mid, 'model': name,
               'n_independent': int(active.sum()), 'n_scored': 0,
               'n_nonfinite': 0, 'evidence_weight': 0.0,
               'v_exp_model': np.nan}
        func = registry.get(name)
        if func is None or not active.any():
            diagnostics.append(row)
            continue
        with np.errstate(all='ignore'):
            result = func(**safe_kwargs(dm))
        raw = np.asarray(result[OUT], float)
        raw_scope = np.broadcast_to(
            np.asarray(result.get('__scope__', np.isfinite(raw)), bool), raw.shape)
        scope = raw_scope & active
        pred = compressibility_correct(raw)
        pfin = scope & np.isfinite(pred)
        q = np.zeros(len(y))
        q[pfin] = 1.0 - np.abs(pred[pfin]-y[pfin])/denom[pfin]
        rel = 1.0 - np.abs(pred-y)/denom
        rel[~np.isfinite(pred)] = np.nan
        for fj in range(n_fac):
            fidx = exp.facility_idx == fj
            fm = pfin & fidx
            if fm.any():
                fac_q[j, fj] = float(np.median(rel[fm]))
                fac_n[j, fj] = int(fm.sum())
            # In scope at this rig but leakage-excluded (the rig is the
            # correlation's own fit source).
            fx = raw_scope & np.isfinite(pred) & fidx & ~active
            if fx.any():
                fac_q_excl[j, fj] = True
                fac_qx[j, fj] = float(np.median(rel[fx]))
                fac_nx[j, fj] = int(fx.sum())
        for dj in range(n_ds):
            di = exp.ds_idx == dj
            fmd = pfin & di
            if fmd.any():
                ds_q[j, dj] = float(np.median(rel[fmd]))
                ds_n[j, dj] = int(fmd.sum())
            fxd = raw_scope & np.isfinite(pred) & di & ~active
            if fxd.any():
                ds_q_excl[j, dj] = True
                ds_qx[j, dj] = float(np.median(rel[fxd]))
                ds_n_excl[j, dj] = int(fxd.sum())
        if not scope.any():
            diagnostics.append(row)
            continue
        finite = pfin
        w = np.where(scope, row_w, 0.0)
        score = weighted_median_value(q, w)
        if np.isfinite(score):
            scores[j] = score
            scored.append(float(score))
            row['v_exp_model'] = score
        row.update({'n_scored': int(scope.sum()),
                    'n_nonfinite': int((scope & ~np.isfinite(pred)).sum()),
                    'evidence_weight': float(w.sum())})
        diagnostics.append(row)
    prior = unvalidated_v_exp(scored, coverage)
    scores[~np.isfinite(scores)] = prior
    for row in diagnostics:
        if not np.isfinite(row['v_exp_model']):
            row['v_exp_model'] = prior
    return {'scores': scores, 'diagnostics': diagnostics,
            'fac_q': fac_q, 'fac_qx': fac_qx, 'fac_q_excl': fac_q_excl,
            'fac_n': fac_n, 'fac_nx': fac_nx,
            'ds_q': ds_q, 'ds_qx': ds_qx, 'ds_q_excl': ds_q_excl,
            'ds_n': ds_n, 'ds_n_excl': ds_n_excl,
            'facilities': list(exp.facility_ids) if n_fac else [],
            'datasets': [d.dataset_id for d in exp.datasets] if n_ds else []}


def year_from_name(name):
    import re
    match = re.search(r'(?<!\d)(18|19|20)\d{2}(?!\d)', str(name))
    return int(match.group(0)) if match else -1


def select_champions(S, V_phys, ids, names, contexts):
    """Highest global score; physics, context size and year break ties."""
    n, m = S.shape
    order = sorted(range(m), key=lambda j: (
        -contexts[j], -year_from_name(names[ids[j]]), ids[j]))
    champion_idx = np.full(n, -1, int)
    for i in range(n):
        ok = np.isfinite(S[i]) & (S[i] >= config.VALIDITY_THRESHOLD)
        if not ok.any():
            continue
        best = np.max(S[i, ok])
        candidates = [j for j in order if ok[j] and S[i, j] == best]
        if len(candidates) > 1:
            best_phys = max(V_phys[i, j] if np.isfinite(V_phys[i, j]) else -np.inf
                            for j in candidates)
            candidates = [j for j in candidates
                          if (V_phys[i, j] if np.isfinite(V_phys[i, j]) else -np.inf)
                          == best_phys]
        champion_idx[i] = candidates[0]
    return champion_idx


def hard_constraint(Y):
    """Only ΔP >= -0.1 Pa. Returns violation mask [N,M] and counts."""
    return np.isfinite(Y) & (Y < -config.HARD_DP_TOL_PA)


def a_rule_scores(rule, model, Y_col, X, data_map, active_mask):
    """Local monotonicity score, adapted from the validated generic routine."""
    n_raw = len(X)
    scores = np.full(active_mask.sum(), np.nan)
    if sorted(model.get('inContext', [])) != sorted(rule['context']):
        return np.full(n_raw, np.nan), 'G4'
    if active_mask.sum() < config.N_MIN_SAMPLES_A:
        return np.full(n_raw, np.nan), 'G2'

    idx_all = np.flatnonzero(active_mask)
    dm = {k: np.asarray(v)[active_mask] for k, v in data_map.items()}
    y = np.asarray(Y_col)[active_mask]
    ctx = {'dm': dm, 'y': y}
    x_rule = np.asarray(rule['input'](**ctx), float)
    y_rule = np.asarray(rule['output'](**ctx), float)
    z = dm['Re_m'] if rule['control_param'] == 'Re_m' else dm[rule['control_param']]
    lo, hi = rule['control_range']
    inr = np.flatnonzero(z >= (-np.inf if lo is None else lo))
    inr = inr[z[inr] <= (np.inf if hi is None else hi)]
    if len(inr) < config.N_MIN_SAMPLES_A:
        return np.full(n_raw, np.nan), 'G2'

    feats = []
    for feat in model['inContext']:
        val = np.asarray(dm[feat], float)
        floor = config.SAFETY_FLOORS.get(feat, 0.0)
        floor = floor[0] if isinstance(floor, tuple) else floor
        ref = max(np.nanquantile(np.abs(val[inr]), 0.1), floor, 1e-12)
        feats.append(np.arcsinh(val/ref))
    C = np.stack(feats, axis=1)[inr]
    if not np.isfinite(C).all():
        return np.full(n_raw, np.nan), 'G1'
    C = C - C.mean(axis=0)
    if C.shape[1] == 1:
        white = C / max(C.std(), 1e-8)
    else:
        cov = np.cov(C.T) + np.eye(C.shape[1])*1e-6
        try:
            white = C @ np.linalg.inv(np.linalg.cholesky(cov)).T
        except np.linalg.LinAlgError:
            ev, evec = np.linalg.eigh(cov)
            white = C @ (evec @ np.diag(1/np.sqrt(np.maximum(ev, 1e-6))) @ evec.T)

    k = min(config.N_MIN_NEIGHBORS_A, len(inr))
    dist, nb = BallTree(white).query(white, k=k)
    xn, yn = x_rule[inr][nb], y_rule[inr][nb]
    xr = rankdata(xn, axis=1)
    yr = rankdata(yn, axis=1)
    xr -= xr.mean(axis=1, keepdims=True)
    yr -= yr.mean(axis=1, keepdims=True)
    den = np.sqrt((xr*xr).sum(axis=1)*(yr*yr).sum(axis=1))
    rho = np.divide((xr*yr).sum(axis=1), den, out=np.zeros(len(inr)), where=den > 1e-12)

    avg_d = dist.mean(axis=1)
    unreliable = avg_d > 2*np.nanmedian(avg_d)
    uniq = np.array([len(np.unique(row))/k for row in yn])
    sensitivity = float(np.nanmean(np.abs(rho)))
    theta = config.A_RULE_C_TAU * np.sqrt(2/(np.pi*max(k-1, 1)))
    if sensitivity < theta or uniq.mean() < 0.3:
        return np.full(n_raw, np.nan), 'G2'

    ybar = yn.mean(axis=1)
    dev = np.abs(yn-ybar[:, None]).mean(axis=1)
    flat = dev <= config.S_MIN_FLOORS[OUT]
    signed = rho if rule['expected_corr'] == 'pos' else -rho
    rho_flat = 1/np.sqrt(max(k-1, 1))
    s = np.clip((signed + config.A_RULE_RHO_0) /
                (config.A_RULE_RHO_0-rho_flat), 0, 1)
    s[flat | unreliable | ~np.isfinite(rho)] = 1.0
    scores[inr] = s

    diag = _a_rule_diag.setdefault((rule['abbrev'], model['name']),
                                   {'rho': [], 'theta': theta,
                                    'n_scored': 0, 'n_flat': 0})
    diag['rho'].extend(rho[np.isfinite(rho)][:200_000-len(diag['rho'])])
    diag['n_scored'] += len(inr)
    diag['n_flat'] += int(flat.sum())

    full = np.full(n_raw, np.nan)
    full[idx_all] = scores
    return full, 'ok'


def _coverage_plots(X, geo, champion, V):
    image_dir = os.path.join(config.REPORTS_DIR, 'report_images')
    os.makedirs(image_dir, exist_ok=True)
    names = [p['name'] for p in config.input_params]
    fig, axes = plt.subplots(2, 3, figsize=(15, 8))
    covered = geo & np.isfinite(V) & (V >= config.VALIDITY_THRESHOLD)
    for ax, name in zip(axes.ravel(), names):
        x = X[name].to_numpy()
        bins = np.quantile(x[geo], np.linspace(0, 1, 11)) if geo.any() else 10
        bins = np.unique(bins)
        if len(bins) < 3:
            ax.set_visible(False)
            continue
        total, _ = np.histogram(x[geo], bins=bins)
        good, _ = np.histogram(x[covered], bins=bins)
        centers = (bins[:-1]+bins[1:])/2
        width = np.diff(bins)*0.85
        ax.bar(centers, 100*good/np.maximum(total, 1), width=width)
        ax.set_title(DISPLAY_NAMES.get(name, name))
        ax.set_ylabel('valid coverage %')
        ax.set_ylim(0, 105)
    fig.tight_layout()
    path = os.path.join(image_dir, 'coverage_profiles.png')
    fig.savefig(path, dpi=140)
    plt.close(fig)
    pd.DataFrame({'covered': covered.astype(int), **{n: X[n] for n in names}}).to_csv(
        os.path.splitext(path)[0]+'.csv', index=False)

    fig, ax = plt.subplots(figsize=(7, 4))
    vals = V[np.isfinite(V)]
    ax.hist(vals, bins=np.linspace(0, 2, 41), color='slategray')
    ax.axvline(config.VALIDITY_THRESHOLD, color='red', ls='--', label='τ')
    ax.set_xlabel('final source-model validity (pre-clip)')
    ax.legend()
    fig.tight_layout()
    path2 = os.path.join(image_dir, 'validity_distribution.png')
    fig.savefig(path2, dpi=140)
    plt.close(fig)


def _validity_histogram(geo, v_champ):
    """Share of the considered design space per champion-validity bin."""
    image_dir = os.path.join(config.REPORTS_DIR, 'report_images')
    os.makedirs(image_dir, exist_ok=True)
    bins = np.linspace(0, 1, 11)
    vals = v_champ[geo & np.isfinite(v_champ)]
    counts, _ = np.histogram(vals, bins=bins)
    portion = 100*counts/max(int(geo.sum()), 1)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(bins[:-1], portion, width=np.diff(bins), align='edge',
           color='#8DA9F2', edgecolor='#2E4B9B', linewidth=1.2)
    ax.axvline(config.VALIDITY_THRESHOLD, color='red', ls='--', lw=1,
               label=fr'$\tau={config.VALIDITY_THRESHOLD}$')
    ax.set_xlabel(r'Validity scores, $v_\mathrm{champ}$')
    ax.set_ylabel('Design space portion [%]')
    ax.set_xlim(0, 1)
    ax.set_ylim(0, max(portion.max()*1.15, 1))
    ax.grid(axis='y', ls=':', alpha=0.5)
    ax.legend()
    fig.tight_layout()
    path = os.path.join(image_dir, 'validity_histogram.png')
    fig.savefig(path, dpi=140)
    plt.close(fig)
    pd.DataFrame({'bin_left': bins[:-1], 'bin_right': bins[1:],
                  'points': counts, 'portion_pct': portion}).to_csv(
        os.path.splitext(path)[0]+'.csv', index=False)


def run(ds_outputs, report=None, image_hash=None, show_mem=False):
    global _a_rule_diag
    _a_rule_diag = {}
    X, dm, geo = ds_outputs['X'], ds_outputs['data_map'], ds_outputs['is_valid']
    Y_ext = ds_outputs['Y_ext']
    meta = ds_outputs['model_metadata']
    ids = [m['model_id'] for m in meta]
    names = {m['model_id']: m['model'] for m in meta}
    cols = [f'{mid}__ΔP' for mid in ids]
    Y = Y_ext.reindex(columns=cols).to_numpy(float)
    n, m = Y.shape
    V = np.where(np.isfinite(Y), 1.0, np.nan)

    scope_map = ds_outputs.get('model_scope', {})
    scope = np.column_stack([
        np.asarray(scope_map.get(mid, np.isfinite(Y[:, j])), bool)
        for j, mid in enumerate(ids)])

    # 2.1 hard constraints
    hc = hard_constraint(Y) if config.HARD_CONSTRAINTS_ENABLED else np.zeros_like(Y, bool)
    V[hc] = 0.0
    hc_rows = []
    for j, mid in enumerate(ids):
        pred = np.isfinite(Y[:, j])
        hc_rows.append({'model_id': mid, 'model': names[mid],
                        'N': int(pred.sum()),
                        'violations': int(hc[:, j].sum()),
                        'violation_pct': 100*hc[:, j].sum()/max(pred.sum(), 1)})
    pd.DataFrame(hc_rows).to_csv(os.path.join('data', 'csv', 'hard_constraints.csv'), index=False)
    if report:
        report.writeln('### 2.1 Hard Constraints\n')
        report.writeln(f'Only $\\Delta P \\ge {-config.HARD_DP_TOL_PA:g}$ Pa is enforced. '
                       f'Violating points are zeroed; absent predictions stay absent. '
                       f'{int(hc.sum())} (model × point) values rejected.\n')
        violators = [(r, j) for j, r in enumerate(hc_rows) if r['violations'] > 0]
        if violators:
            report.writeln('| Model | Violations | In-scope points | Affected in-scope |')
            report.writeln('|---|---:|---:|---:|')
            for r, j in violators:
                report.writeln(f"| {r['model']} | {r['violations']} | "
                               f"{int(scope[:, j].sum())} | "
                               f"{100*hc[:, j].sum()/max(int(scope[:, j].sum()), 1):.3f}% |")
            report.writeln('')

    # 2.2 A-rules
    a_rows = []
    A_factor = np.ones_like(V)
    for j, mid in enumerate(ids):
        model = next(x for x in config.src_models if x['name'] == names[mid])
        active = np.isfinite(Y[:, j]) & geo
        factors = []
        row = {'model_id': mid, 'model': names[mid]}
        for rule in config.a_rules:
            score, status = a_rule_scores(rule, model, Y[:, j], X, dm, active)
            row[rule['abbrev']] = status
            good = np.isfinite(score)
            factors.append(np.where(good, score, 1.0))
            row[rule['abbrev']+'_scored'] = int(good.sum())
        if factors:
            af = np.minimum.reduce(factors)
            A_factor[:, j] = np.where(active, af, np.nan)
            V[:, j] *= A_factor[:, j]
        a_rows.append(row)
    pd.DataFrame(a_rows).to_csv(os.path.join('data', 'csv', 'a_rules.csv'), index=False)
    if report:
        report.writeln('### 2.2 A-type Rules\n')
        report.writeln('LST/TST applied only where model and rule contexts match exactly; '
                       '40 active points and 40 neighbors, asinh scaling + covariance whitening, '
                       'distance/sensitivity/flatness/uniqueness gates, worst-rule combination.\n')
        scored = sum(r['LST_scored']+r['TST_scored'] for r in a_rows)
        report.writeln(f'Rule/model score arrays produced: **{scored}**.\n')
        _RESULT = {'ok': 'passed', 'G1': 'failed', 'G2': 'skipped (G2)',
                   'G4': 'skipped (G4)'}

        def _rule_stats(abbrev, model_names):
            stats = {'ok': 0, 'G2': 0, 'G4': 0, 'G1': 0}
            rho, flats = [], []
            for name in model_names:
                d = _a_rule_diag.get((abbrev, name))
                if d:
                    rho.append(np.abs(np.asarray(d['rho'], float)))
                    flats.append(int(d['n_flat']))
            for r in a_rows:
                stats[r[abbrev]] = stats.get(r[abbrev], 0) + 1
            med_rho = (float(np.median(np.concatenate(rho)))
                       if rho else None)
            return stats, med_rho, flats

        names_all = [r['model'] for r in a_rows]
        per_rule = {rule['abbrev']: _rule_stats(rule['abbrev'], names_all)
                    for rule in config.a_rules}
        g_stats = {'passed': 0, 'G2': 0, 'G4': 0, 'G1': 0}
        for rule in config.a_rules:
            for k, v in per_rule[rule['abbrev']][0].items():
                g_stats[k] = g_stats.get(k, 0) + v
        g_rho = [np.abs(np.asarray(_a_rule_diag[(a, n)]['rho'], float))
                 for a in per_rule for n in names_all
                 if (a, n) in _a_rule_diag]
        g_flats = [int(_a_rule_diag[(a, n)]['n_flat'])
                   for a in per_rule for n in names_all
                   if (a, n) in _a_rule_diag]
        n_models = len(a_rows)

        def _pct(c, n):
            return f'{c} ({100*c/max(n, 1):.0f}%)'

        def _med(v):
            return '—' if v is None else f'{v:.3f}'

        def _flat_median(vals):
            nz = [v for v in vals if v > 0]
            return float(np.median(nz)) if nz else None

        report.writeln('| Scope | Passed | Skipped (G2) | Skipped (G4) | '
                       'Median $|\\rho|$ | Flat-skips Σ | Flat-skips median |')
        report.writeln('|---|---:|---:|---:|---:|---:|---:|')
        for rule in config.a_rules:
            abbrev = rule['abbrev']
            st, mr, fl = per_rule[abbrev]
            report.writeln(
                f"| {abbrev} | {_pct(st['ok'], n_models)} "
                f"| {_pct(st['G2'], n_models)} | {_pct(st['G4'], n_models)} "
                f"| {_med(mr)} | {sum(fl)} | {_med(_flat_median(fl))} |")
        g_mr = (float(np.median(np.concatenate(g_rho))) if g_rho else None)
        report.writeln(
            f"| Global | {_pct(g_stats['ok'], 2*n_models)} "
            f"| {_pct(g_stats['G2'], 2*n_models)} "
            f"| {_pct(g_stats['G4'], 2*n_models)} "
            f"| {_med(g_mr)} | {sum(g_flats)} | "
            f"{_med(_flat_median(g_flats))} |")
        report.writeln('')

        for rule in config.a_rules:
            abbrev = rule['abbrev']
            report.writeln(f'#### Rule {abbrev}\n')
            report.writeln('| Model | Result | Median $|\\rho|$ | Flat-skips |')
            report.writeln('|---|---|---:|---:|')
            for r in a_rows:
                d = _a_rule_diag.get((abbrev, r['model']))
                rho = np.asarray(d['rho']) if d else np.empty(0)
                med = f'{np.median(np.abs(rho)):.3f}' if len(rho) else '—'
                flats = (f"{d['n_flat']} "
                         f"({100*d['n_flat']/max(d['n_scored'], 1):.1f}%)"
                         if d else '—')
                report.writeln(f"| {r['model']} | {_RESULT[r[abbrev]]} "
                               f"| {med} | {flats} |")
            report.writeln('')
        report.writeln(
            '`Median |ρ|` — local monotonicity: Spearman rank correlation between the '
            'rule input and the model output over the 40 nearest neighbors of each point '
            '(asinh-scaled, whitened context space). A rule is applied to a model only if '
            'its sensitivity exceeds the noise floor $\\theta=0.128$ (expected $|\\rho|$ '
            'under independence); points with $|\\rho|$ above the noise floor but in the '
            'wrong direction are penalized, weak positive trends are not. '
            '`Flat-skips` — positions exempted from scoring because the local output '
            'variation lies below the $\\Delta P$ noise floor (no usable $\\rho$ evidence); '
            'they are treated as neutral, not a penalty. Flat-skips medians are calculated '
            'among non-zero values only; flat-skip percentages are relative to the '
            'in-range scored positions of the same rule-model pair. '
            'skipped (G2): insufficient in-range samples or failed global gates; '
            'skipped (G4): model context does not match the rule context; '
            'failed (G1): non-finite context features. '
            'A model affected by several rules takes the worst rule score.\n')

    # Model-level coverage and independent experimental accuracy.
    exp = ds_outputs.get('exp_layer')
    coverage = 0.0
    if exp is not None and len(exp.X):
        y_exp = np.asarray(exp.Y, float)[:, 0]
        coverage = exp_design_coverage(
            X.reindex(columns=[p['name'] for p in config.input_params]).loc[geo],
            np.asarray(exp.X, float)[np.isfinite(y_exp)], config.V_EXP_COVERAGE_BINS)
    V_cov, n_scope, n_bad = coverage_scores(V, scope, geo)
    exp_diag = experimental_accuracy_scores(exp, ids, names, coverage)
    V_exp_model, exp_rows = exp_diag['scores'], exp_diag['diagnostics']
    fac_q, fac_q_excl = exp_diag['fac_q'], exp_diag['fac_q_excl']

    # Extended per-model × per-dataset agreement table for deeper analysis
    # (superset of the §2.5 champion table: all 49 models, dataset granularity,
    # point counts, and leakage-excluded own-fit cells included).
    if exp is not None and len(exp.datasets):
        q_rows = []
        for j, mid in enumerate(ids):
            for dj, dset in enumerate(exp.datasets):
                q_rows.append({
                    'model_id': mid, 'model': names[mid],
                    'dataset_id': dset.dataset_id,
                    'facility_id': dset.facility_id,
                    'n_in_scope': int(exp_diag['ds_n'][j, dj]),
                    'median_q': exp_diag['ds_q'][j, dj],
                    'n_excluded': int(exp_diag['ds_n_excl'][j, dj]),
                    'median_q_excluded': exp_diag['ds_qx'][j, dj],
                })
        pd.DataFrame(q_rows).to_csv(
            os.path.join('data', 'csv', 'model_dataset_q.csv'), index=False)
    contexts = [len(next(x for x in config.src_models
                         if x['name'] == names[mid]).get('inContext', []))
                for mid in ids]
    S = V * V_cov[None, :] * V_exp_model[None, :]
    # Selected before the §2.5 report block so champion-level diagnostics can
    # be printed there; identical to the selection used for §2.9.
    champion_idx = select_champions(S, V, ids, names, contexts)
    np.savez_compressed(os.path.join(config.REPORTS_DIR, 'model_scores.npz'),
                        Y=Y, V_phys=V, S=S, scope=scope,
                        V_cov=V_cov, V_exp_model=V_exp_model,
                        n_scope=n_scope, n_bad=n_bad, ids=np.asarray(ids))
    score_rows = []
    for j, mid in enumerate(ids):
        row = {'model_id': mid, 'model': names[mid],
               'context_size': contexts[j], 'year': year_from_name(names[mid]),
               'n_scope_geo': int(n_scope[j]), 'n_bad': int(n_bad[j]),
               'v_cov': V_cov[j], 'v_exp_model': V_exp_model[j]}
        if j < len(exp_rows):
            row.update({k: v for k, v in exp_rows[j].items()
                        if k not in {'model_id', 'model'}})
        score_rows.append(row)
    scores_df = pd.DataFrame(score_rows)
    scores_df.to_csv(os.path.join('data', 'csv', 'model_scores.csv'), index=False)
    if report:
        report.writeln('### 2.5 Global Model Scores\n')
        data_driven = bool(exp_rows) and coverage >= config.V_EXP_PRIOR_MIN_COVERAGE and any(
            r['n_scored'] > 0 for r in exp_rows)
        prior = unvalidated_v_exp(
            [r['v_exp_model'] for r in exp_rows if r['n_scored'] > 0], coverage)
        report.writeln('Coverage: fraction of in-scope considered points with '
                       '$v_\\mathrm{phys}\\ge\\tau$; in-scope non-finite predictions fail. '
                       'Experimental accuracy: dataset-balanced weighted median of '
                       '$1-|y-\\hat y|/\\max(|y|,5\\,\\mathrm{Pa})$ over independent '
                       'in-scope corpus rows; non-finite predictions score 0. '
                       f"Models without scored evidence take "
                       f"$v_\\mathrm{{exp}}^{{(m)}}={prior:.3f}$: "
                       + ('the median of the scored models' if data_driven
                          else 'the fallback value')
                       + f", since experimental data occupy {coverage:.1%} of the "
                       f"design space (share of ${config.V_EXP_COVERAGE_BINS}^6$ "
                       'equal-population cells over the considered design space '
                       'holding at least one data row), '
                       + ('above' if coverage >= config.V_EXP_PRIOR_MIN_COVERAGE
                          else 'below')
                       + f" the {config.V_EXP_PRIOR_MIN_COVERAGE:.0%} threshold.\n")
        report.writeln('| Model | Design points in scope | Failed points in scope | '
                       '$v_\\mathrm{cov}$ | Exp/CFD points in scope | '
                       '$v_\\mathrm{exp}^{(m)}$ |')
        report.writeln('|---|---:|---:|---:|---:|---:|')
        for row in sorted(score_rows, key=lambda r: (r['year'], r['model'])):
            report.writeln(
                f"| {row['model']} | {row['n_scope_geo']} | {row['n_bad']} | "
                f"{row['v_cov']:.3f} | {row.get('n_scored', 0)} | "
                f"{row['v_exp_model']:.3f} |")
        report.writeln('')
        if exp_diag['ds_q'].shape[1] and exp is not None:
            # Rows ordered by the champion's share of the covered design space
            # (same ordering as the §2.9 selection list), descending.
            def _share(mid):
                j = ids.index(mid)
                return int(np.sum((champion_idx == j) & geo))
            champ_ids = sorted(set(np.asarray(ids)[champion_idx[champion_idx >= 0]]),
                               key=lambda mid: (-_share(mid), mid))
            if champ_ids:
                import re as _re
                dsets = exp_diag['datasets']
                # datasets sorted by the year embedded in their id, then by id
                order = sorted(range(len(dsets)), key=lambda dj: (
                    int(_re.search(r'(\d{4})', dsets[dj]).group(1)), dsets[dj]))
                ds_q = exp_diag['ds_q'][:, order]
                ds_q_excl = exp_diag['ds_q_excl'][:, order]
                dsets = [dsets[dj] for dj in order]
                report.writeln('Champion–data agreement per dataset, '
                               '$q=\\operatorname*{median}_{e\\in\\mathcal{E}_{dm}}\\!'
                               '\\left(1-\\frac{|y_e-\\hat y_e|}{\\max(|y_e|,5\\,\\mathrm{Pa})}\\right)$, '
                               'where $\\mathcal{E}_{dm}$ are the leakage-admitted '
                               'in-scope points of dataset $d$ for model $m '
                               '(datasets of one facility are reported separately, '
                               'e.g. the nikitin2026 blower and compressor runs). '
                               'One failed dataset is a single vote in the '
                               'dataset-balanced $v_\\mathrm{exp}^{(m)}$ and may stay '
                               'hidden there; this table exposes it. "—" marks datasets '
                               'with no in-scope points; "excl." marks datasets where '
                               'the model is in scope but the dataset is its own fit '
                               'source (leakage-excluded).\n')
                report.writeln('| Champion | ' + ' | '.join(dsets) + ' |')
                report.writeln('|---|' + '---:|'*len(dsets))
                for mid in champ_ids:
                    j = ids.index(mid)
                    cells = []
                    for dj in range(ds_q.shape[1]):
                        if np.isfinite(ds_q[j, dj]):
                            cells.append(f'{ds_q[j, dj]:.3f}')
                        elif ds_q_excl[j, dj]:
                            cells.append('excl.')
                        else:
                            cells.append('—')
                    report.writeln(f'| {names[mid]} | ' + ' | '.join(cells) + ' |')
                report.writeln('')

    # 2.9 champion: highest global score, then physics/context/year tie-breaks.
    # (champion_idx computed before the §2.5 report block)
    champion_id = np.full(n, '', dtype=object)
    has = champion_idx >= 0
    champion_id[has] = np.asarray(ids)[champion_idx[has]]
    v_champ = np.full(n, np.nan)
    V_champ_raw = np.full(n, np.nan)
    V_phys_champ = np.full(n, np.nan)
    V_cov_champ = np.full(n, np.nan)
    V_exp_champ = np.full(n, np.nan)
    Y_champ = np.full(n, np.nan)
    for i in np.flatnonzero(has):
        j = champion_idx[i]
        v_champ[i] = S[i, j]
        V_champ_raw[i] = S[i, j]
        V_phys_champ[i] = V[i, j]
        V_cov_champ[i] = V_cov[j]
        V_exp_champ[i] = V_exp_model[j]
        Y_champ[i] = Y[i, j]
    V_champ = np.clip(V_champ_raw, 0, 1)

    champion = pd.DataFrame({
        'champion_id': champion_id, 'has_champion': has,
        'v_champ': v_champ,
        'v_phys': V_phys_champ,
        'v_cov': V_cov_champ,
        'v_exp_model': V_exp_champ,
        'model': [names.get(c, '') for c in champion_id],
        'n_eligible': (np.isfinite(S) &
                       (S >= config.VALIDITY_THRESHOLD)).sum(axis=1),
    }, index=X.index)
    Ydf = pd.DataFrame({OUT: Y_champ}, index=X.index)
    Vdf = pd.DataFrame({OUT: V_champ}, index=X.index)
    Vpredf = pd.DataFrame({OUT: V_phys_champ}, index=X.index)
    Vcovdf = pd.DataFrame({OUT: V_cov_champ}, index=X.index)
    Vexpdf = pd.DataFrame({OUT: V_exp_champ}, index=X.index)
    champion.to_csv(os.path.join('data', 'csv', 'champion_selection.csv'))
    Ydf.to_csv(os.path.join('data', 'csv', 'champion_predictions.csv'))
    Vdf.to_csv(os.path.join('data', 'csv', 'champion_validity.csv'))
    Vpredf.to_csv(os.path.join('data', 'csv', 'champion_physics_validity.csv'))
    Vcovdf.to_csv(os.path.join('data', 'csv', 'champion_coverage_score.csv'))
    Vexpdf.to_csv(os.path.join('data', 'csv', 'champion_experimental_score.csv'))
    pd.DataFrame(Y, columns=ids).to_csv(os.path.join('data', 'csv', 'model_predictions.csv'))

    n_cons = int(geo.sum())
    n_ok = int((has & geo).sum())
    _validity_histogram(geo, V_champ)
    if report:
        report.writeln('### 2.9 Champion Selection\n')
        report.writeln(f'Highest $S_i=v_{{\\mathrm{{phys}},i}}v_{{\\mathrm{{cov}}}}^{{(m)}}'
                       f'v_{{\\mathrm{{exp}}}}^{{(m)}}$ wins among $S_i\\ge{config.VALIDITY_THRESHOLD}$. '
                       'Exact score ties break by $v_{\\mathrm{phys},i}$, then context '
                       'size, then year descending.\n')
        winners = champion.loc[has & geo, 'model'].value_counts()
        report.writeln(f'**{len(winners)}** champions selected; '
                       f'**{n_ok}/{n_cons}** considered points have a champion '
                       f'({100*n_ok/max(n_cons,1):.1f}%).\n')
        if len(winners):
            report.writeln('| Champion | Points | Share of covered |')
            report.writeln('|---|---:|---:|')
            minor_n, minor_count = 0, 0
            for name, count in winners.items():
                if count/max(n_ok, 1) >= 0.005:
                    report.writeln(f'| {name} | {count} | {100*count/n_ok:.1f}% |')
                else:
                    minor_n += 1
                    minor_count += int(count)
            if minor_n:
                report.writeln(f'| *Other champions with shares <0.5%* '
                               f'| {minor_count} | {100*minor_count/n_ok:.1f}% |')
            report.writeln('')
        report.writeln('![Validity distribution]'
                       '(report_images/validity_histogram.png)\n')
        # Champion-data deviation diagnostics, with leakage exclusion.
        if exp is not None and len(exp.datasets):
            dev_delta, dev_k = [], []
            for mid in np.unique(champion_id[has]):
                sel = has & (champion_id == mid)
                name = names[mid]
                ve, dev = exp.support_outputs(X[sel], Y_champ[sel],
                                              excluded_models=[name+'pressure'])
                if dev and dev[0][0]:
                    dev_delta.extend(dev[0][0])
                    dev_k.extend(dev[0][1])
            if dev_delta:
                d, w = np.concatenate(dev_delta), np.concatenate(dev_k)
                order = np.argsort(d)
                d, w = d[order], w[order]
                cw = (np.cumsum(w)-0.5*w)/np.sum(w)
                qs = np.interp([0.5, 0.6, 0.75, 0.9], cw, d)
                report.writeln('Champion–data weighted deviation quantiles used for '
                               f'$e_1/e_2$ calibration: q50={qs[0]:.2f}, q60={qs[1]:.2f}, '
                               f'q75={qs[2]:.2f}, q90={qs[3]:.2f}; '
                               f'currently $e_1={config.essential_params[0]["e1"]}$, '
                               f'$e_2={config.essential_params[0]["e2"]}$.\n')

    _coverage_plots(X, geo, champion, V_champ)
    if report:
        log_names = [DISPLAY_NAMES.get(p['name'], p['name'])
                     for p in config.input_params if p.get('logScaling')]
        report.writeln('Coverage per input parameter over the considered design '
                       'space. Bars are equal-count deciles, so their widths '
                       'reflect the sampling density: log-scaled parameters '
                       f'({", ".join(log_names)}) produce narrow bars bunched at '
                       'the low end and a wide upper-tail bar under linear axes; '
                       'duplicate quantile edges (parameter plateaus) are merged '
                       'into wider bars.\n')
        report.writeln('![Coverage profiles](report_images/coverage_profiles.png)\n')

    all_outputs = dict(ds_outputs)
    all_outputs.update({
        'a_rule_rows': a_rows,
        'V_ext': V, 'Y_ext': Y_ext, 'Y_matrix': Y, 'V_matrix': V,
        'model_ids': ids, 'model_names': names,
        'champion': champion, 'champion_id': champion_id,
        'champion_idx': champion_idx, 'has_champion': has,
        'V_champion': Vdf, 'V_champion_phys': Vpredf,
        'V_cov_champion': Vcovdf, 'V_exp_model_champion': Vexpdf,
        'V_exp_model': V_exp_model, 'V_cov_model': V_cov,
        'model_scores': scores_df, 'Y_champion': Ydf,
    })
    return all_outputs
