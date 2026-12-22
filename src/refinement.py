"""Incremental Sobol-level summaries and stability decisions (no separate CLI)."""
import json
import os

import numpy as np
import pandas as pd
from scipy.stats import beta

import config

DRIFT_KEYS = ('share_tv', 'a_cov_change_pp', 'blind_rate_change',
              'old_n', 'old_champion_id_agreement',
              'old_pred_median_rel_change', 'old_pred_p90_rel_change',
              'old_validity_median_abs_change', 'old_validity_p90_abs_change',
              'old_blind_jaccard', 'new_n_cons', 'new_blind_n', 'new_blind_rate')


def blind_upper95(k, n):
    """Clopper–Pearson one-sided-style two-sided 95% upper bound."""
    if n <= 0:
        return 1.0
    if k >= n:
        return 1.0
    return float(beta.ppf(0.975, k+1, n-k))


def champion_shares(outputs):
    champ = outputs['champion']
    geo = np.asarray(outputs['is_valid'], bool)
    ids = np.asarray(champ['champion_id'], object)[geo]
    counts = {}
    for mid in ids:
        key = str(mid) if mid else 'BLIND'
        counts[key] = counts.get(key, 0)+1
    n = max(int(geo.sum()), 1)
    return {k: v/n for k, v in counts.items()}


def share_tv(prev, curr):
    keys = set(prev) | set(curr)
    return 0.5*sum(abs(prev.get(k, 0.0)-curr.get(k, 0.0)) for k in keys)


def a_coverage(outputs):
    """Fraction of champion-covered points whose champion is rule-eligible."""
    rows = outputs.get('a_rule_rows', [])
    elig = {}
    for r in rows:
        elig[r['model_id']] = {
            'LST': r.get('LST') == 'ok' and r.get('LST_scored', 0) > 0,
            'TST': r.get('TST') == 'ok' and r.get('TST_scored', 0) > 0,
        }
    cid = outputs['champion_id']
    has = outputs['has_champion']
    geo = np.asarray(outputs['is_valid'], bool)
    covered = has & geo
    out = {}
    for rule in ('LST', 'TST'):
        n = int(covered.sum())
        hit = sum(1 for i in np.flatnonzero(covered)
                  if elig.get(cid[i], {}).get(rule, False))
        out[rule] = {'eligible_champion_points': hit,
                     'champion_coverage': hit/max(n, 1),
                     'eligible_models': sum(1 for e in elig.values() if e[rule])}
    out['passed_models'] = sum(1 for e in elig.values() if e['LST'] or e['TST'])
    out['total_models'] = len(elig)
    return out


def compare_old(prev, curr):
    """Compare at identical rows present in the previous Sobol prefix."""
    n_old = len(prev['X'])
    geo_old = np.asarray(prev['is_valid'], bool)
    cid0 = np.asarray(prev['champion_id'], object)[:n_old]
    cid1 = np.asarray(curr['champion_id'], object)[:n_old]
    y0 = prev['Y_champion']['ΔP'].to_numpy(float)[:n_old]
    y1 = curr['Y_champion']['ΔP'].to_numpy(float)[:n_old]
    v0 = prev['V_champion']['ΔP'].to_numpy(float)[:n_old]
    v1 = curr['V_champion']['ΔP'].to_numpy(float)[:n_old]
    valid = geo_old & np.isfinite(y0) & np.isfinite(y1)
    rel = np.abs(y1[valid]-y0[valid])/np.maximum(np.abs(y0[valid]), 5.0)
    same = cid0 == cid1
    blind0 = ~np.isfinite(v0) | (v0 < config.VALIDITY_THRESHOLD)
    blind1 = ~np.isfinite(v1) | (v1 < config.VALIDITY_THRESHOLD)
    both_considered = geo_old
    b0, b1 = blind0[both_considered], blind1[both_considered]
    if b0.any() and b1.any():
        inter = np.count_nonzero(b0 & b1)
        union = np.count_nonzero(b0 | b1)
        jaccard = inter/max(union, 1)
    elif not b0.any() and not b1.any():
        jaccard = 1.0
    else:
        jaccard = 0.0
    return {
        'old_n': int(geo_old.sum()),
        'old_champion_id_agreement': float(np.mean(same[geo_old])) if geo_old.any() else None,
        'old_pred_median_rel_change': float(np.median(rel)) if len(rel) else None,
        'old_pred_p90_rel_change': float(np.quantile(rel, .9)) if len(rel) else None,
        'old_validity_median_abs_change': float(np.nanmedian(np.abs(v1-v0))) if geo_old.any() else None,
        'old_validity_p90_abs_change': float(np.nanquantile(np.abs(v1-v0), .9)) if geo_old.any() else None,
        'old_blind_jaccard': float(jaccard),
    }


def summarize(outputs, m, raw_n, prev=None):
    geo = np.asarray(outputs['is_valid'], bool)
    v = outputs['V_champion']['ΔP'].to_numpy(float)
    blind = int((geo & (~np.isfinite(v) | (v < config.VALIDITY_THRESHOLD))).sum())
    n = int(geo.sum())
    a = a_coverage(outputs)
    s = {
        'm': int(m), 'n_raw': int(raw_n), 'n_cons': n,
        'blind_n': blind, 'blind_rate': blind/max(n, 1),
        'blind_upper95': blind_upper95(blind, n),
        'n_gap_rules': int(len(outputs.get('blind_spots', []))),
        'a_lst_models': a['LST']['eligible_models'],
        'a_tst_models': a['TST']['eligible_models'],
        'a_passed_models': a['passed_models'],
        'n_models_total': a['total_models'],
        'a_lst_champ_cov': a['LST']['champion_coverage'],
        'a_tst_champ_cov': a['TST']['champion_coverage'],
        'champion_shares': champion_shares(outputs),
    }
    if prev is not None and '_outputs' in prev:
        n_old_raw = int(prev['n_raw'])
        new_geo = geo[n_old_raw:]
        new_v = v[n_old_raw:]
        new_blind = int((new_geo & (~np.isfinite(new_v) |
                                    (new_v < config.VALIDITY_THRESHOLD))).sum())
        s['new_n_cons'] = int(new_geo.sum())
        s['new_blind_n'] = new_blind
        s['new_blind_rate'] = new_blind/max(int(new_geo.sum()), 1)
        s['share_tv'] = share_tv(prev['champion_shares'], s['champion_shares'])
        s['a_cov_change_pp'] = 100*max(
            abs(s['a_lst_champ_cov']-prev['a_lst_champ_cov']),
            abs(s['a_tst_champ_cov']-prev['a_tst_champ_cov']))
        s['blind_rate_change'] = abs(s['blind_rate']-prev['blind_rate'])
        s.update(compare_old(prev['_outputs'], outputs))
    elif prev is not None:
        # Restored history row: keep prior computed drift/block metrics.
        for key in DRIFT_KEYS:
            if key in prev:
                s[key] = prev[key]
    if prev is not None:
        # Missing prior drift (e.g. first stored row) must remain neutral.
        for key in DRIFT_KEYS:
            s.setdefault(key, None)
    return s


def blind_ci_tolerance(s):
    """Allowed absolute half-width: max(floor, relative x blind rate)."""
    return max(config.REFINE_BLIND_CI_HALFWIDTH,
               config.REFINE_BLIND_CI_RELATIVE*s['blind_rate'])


def blind_precision_ok(s):
    """Current-level Monte Carlo precision of the blind-rate estimate."""
    halfwidth = s['blind_upper95'] - s['blind_rate']
    return halfwidth <= blind_ci_tolerance(s), halfwidth


def stability(s, prev, check_precision=True):
    """Return (is_stable, reasons); two consecutive stable levels stop.

    check_precision=False evaluates only structural/drift criteria. The
    current-level blind CI is checked separately before stopping refinement,
    because its cumulative half-width is monotone and need not pass twice.
    """
    if prev is None:
        return False, ['first level']
    reasons = []
    if s.get('share_tv') is not None and s['share_tv'] > config.REFINE_SHARE_TV:
        reasons.append(f"champion TV {s['share_tv']:.3f}>{config.REFINE_SHARE_TV}")
    if (s.get('a_cov_change_pp') is not None and
            s['a_cov_change_pp'] > config.REFINE_A_COVERAGE_PP):
        reasons.append(f"A-rule Δ{s['a_cov_change_pp']:.2f}pp")
    if (s.get('blind_rate_change') is not None and
            s['blind_rate_change'] > config.REFINE_BLIND_RATE_DELTA):
        reasons.append(f"blind Δ{s['blind_rate_change']:.4f}")
    pred = s.get('old_pred_median_rel_change')
    if pred is not None and pred > config.REFINE_OLD_PRED_REL:
        reasons.append(f"old-point ΔP drift {pred:.3f}")
    vchg = s.get('old_validity_p90_abs_change')
    if vchg is not None and vchg > 0.05:
        reasons.append(f"old-point validity p90 Δ{vchg:.3f}")
    # The upper confidence bound approaches the material blind fraction as n
    # grows, so its absolute level is not a Sobol-convergence target. Gate its
    # half-width instead; the blind rate itself remains visible in the report.
    if check_precision:
        precision_ok, ci_halfwidth = blind_precision_ok(s)
        if not precision_ok:
            reasons.append(f"blind CI halfwidth {100*ci_halfwidth:.3f}pp>"
                           f"{100*blind_ci_tolerance(s):g}pp")
    # Gap rule stability only matters when rules exist.
    if s['n_gap_rules'] or prev.get('n_gap_rules', 0):
        if s.get('old_blind_jaccard', 1.0) < config.REFINE_GAP_JACCARD:
            reasons.append(f"blind-region Jaccard {s['old_blind_jaccard']:.2f}")
    return not reasons, reasons or ['all stability criteria passed']


def write_history(history, path_dir=config.REPORTS_DIR):
    os.makedirs(path_dir, exist_ok=True)
    plain = [{k: v for k, v in h.items() if not k.startswith('_')} for h in history]
    with open(os.path.join(path_dir, 'refinement_history.json'), 'w', encoding='utf-8') as f:
        json.dump(plain, f, indent=2)
    df = pd.DataFrame(plain)
    df.to_csv(os.path.join(path_dir, 'refinement_history.csv'), index=False)
    cols = ['m', 'n_cons', 'blind_n', 'blind_rate', 'blind_upper95',
            'a_lst_models', 'a_tst_models', 'a_passed_models', 'n_models_total',
            'a_lst_champ_cov', 'a_tst_champ_cov',
            'share_tv', 'a_cov_change_pp', 'old_pred_median_rel_change',
            'old_validity_p90_abs_change', 'new_blind_n', 'new_blind_rate',
            'old_champion_id_agreement', 'old_blind_jaccard', 'n_gap_rules',
            'stable', 'stop_after']
    view = df[[c for c in cols if c in df.columns]]
    with open(os.path.join(path_dir, 'refinement_history.md'), 'w', encoding='utf-8') as f:
        f.write(report_table(view))
    return view


def report_table(df):
    lines = ['## Sobol Refinement History\n',
             'Each row uses the cumulative considered population. Drift columns '
             'compare identical previous-prefix rows; TV includes the blind class.\n',
             '| m | I_cons | Blind points | Blind rate (95% upper) | Models skipped A-rules | '
             'A-rules coverage | Champions coverage stabilization (→0) | ΔP median drift | Validity drift | '
             'Champion drift | Blind Jaccard | Gap rules | Decision |',
             '|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|']
    for _, r in df.iterrows():
        def f(key, fmt='{:.3f}'):
            return '—' if pd.isna(r.get(key, np.nan)) else fmt.format(r[key])
        decision = 'stop' if r.get('stop_after', False) else (
            'stable' if r.get('stable', False) else 'refine')
        new_b = f('new_blind_n', '{:.0f}')
        blind_pts = (f"{int(r['blind_n'])} (+{new_b})" if new_b != '—'
                     else f"{int(r['blind_n'])} (—)")
        cov = max(r.get('a_lst_champ_cov', np.nan), r.get('a_tst_champ_cov', np.nan))
        cov_str = '—' if pd.isna(cov) else f'{cov:.1%}'
        pp = f('a_cov_change_pp', '{:.1f}')
        if pp != '—' and cov_str != '—':
            cov_str += f' (+{pp}%)'
        passed = ('—' if pd.isna(r.get('a_passed_models', np.nan)) or
                  pd.isna(r.get('n_models_total', np.nan))
                  else f"{int(r['n_models_total'] - r['a_passed_models'])}"
                       f"/{int(r['n_models_total'])}")
        agree = r.get('old_champion_id_agreement', np.nan)
        champ_drift = '—' if pd.isna(agree) else f'{100*(1-float(agree)):.1f}%'
        lines.append(
            f"| {int(r['m'])} | {int(r['n_cons'])} | {blind_pts} | "
            f"{f('blind_rate', '{:.3%}')} ({f('blind_upper95', '{:.2%}')}) | "
            f"{passed} | {cov_str} | {f('share_tv')} | "
            f"{f('old_pred_median_rel_change')} | "
            f"{f('old_validity_p90_abs_change')} | "
            f"{champ_drift} | "
            f"{f('old_blind_jaccard', '{:.2f}')} | {int(r['n_gap_rules'])} | {decision} |")
    lines.append('')
    lines.append(
        '**Columns**: `m` — Sobol level (2^m sampled points); `I_cons` — cumulative '
        'considered points after manufacturability bounds; `Blind points` — cumulative '
        'blind points, with the points added by this increment in parentheses; '
        '`Blind rate (95% upper)` — blind share of I_cons and its one-sided 95% upper '
        'confidence bound; `Models skipped A-rules` — models without applicable '
        'A-rule scores (total evaluated minus models eligible under LST or TST); '
        'these compete for champion at neutral, unmodified validity; `A-rules coverage` — share of '
        'champion-covered points whose champion passed an A-rule (larger of the LST/TST '
        'values), with the change vs. the previous prefix in parentheses; '
        '`Champions coverage stabilization (→0)` — total-variation distance of champion-share '
        'distributions between prefixes, tending to 0 as champion composition stabilizes; '
        '`ΔP median drift` — median relative ΔP change on points shared with the previous '
        'prefix; `Validity drift` — 90th-percentile absolute validity change on shared '
        'points; `Champion drift` — share of shared points whose champion model changed '
        '(0% means no flips); `Blind Jaccard` — overlap of blind-point sets between '
        'prefixes; `Gap rules` — localized blind-spot rules that survived detection; '
        '`Decision` — refinement control (refine / stable / stop).')
    return '\n'.join(lines)
