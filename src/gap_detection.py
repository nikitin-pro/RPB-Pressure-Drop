"""Decision-tree extraction of blind regions in the 6D dry design space."""
import re

import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, _tree

import config


def _format_rule_latex(s):
    """Convert a rule string to LaTeX math format for display.

    Transforms variable names with subscripts into LaTeX notation:
      - `base_sub1_sub2_sub3` where each `_` adds a subscript level → base_{sub1,sub2,sub3}
      - Slash ratios (L/D, D_p/D) are left intact.
    """
    # Collapse double underscores to single
    s = re.sub(r'_+', '_', s)

    # Unicode letters (incl. Greek) that may appear in param names
    _LETTER = r'[A-Za-z\u0391-\u03C9\u03D1]'

    def replace_var(match):
        base = match.group(1)
        levels = [lv for lv in match.group(2).split('_') if lv]
        if len(levels) >= 2 or (len(levels) == 1 and len(levels[0]) > 1):
            return f"{base}_{{{','.join(levels)}}}"
        return f"{base}_{levels[0]}" if levels else base

    result = re.sub(
        rf'({_LETTER}+)_({_LETTER}[A-Za-z0-9]*(?:_{_LETTER}[A-Za-z0-9]*)*)',
        replace_var, s)

    _greek_map = {'φ': r'\phi', 'ε': r'\varepsilon', 'σ': r'\sigma',
                  'χ': r'\chi', 'Δ': r'\Delta'}
    for uni, latex in _greek_map.items():
        result = result.replace(uni, latex)
    return f'${result}$'


# Display labels for input params and derived ratio columns (cosmetic).
_param_display = {
    'D':      'D',
    'L':      'L',
    'D_p':    'D_p',
    'phi_s':  'φ_s',
    'ε':      'ε',
    'U_s_G_in': 'U_s',
    'L/D':    'L/D',
    'D_p/D':  'D_p/D',
}


def _keep_maximal(rows):
    """Drop rules whose point mask is contained in another rule's mask.

    Inert-bound relaxation can turn disjoint tree leaves into nested rule
    boxes; only the maximal (largest) regions are reported.
    """
    masks = [r['_mask'] for r in rows]
    keep = []
    for i, mi in enumerate(masks):
        contained = any(
            (mj.sum() > mi.sum() and not (mi & ~mj).any())          # strict superset
            or (mj.sum() == mi.sum() and not (mi ^ mj).any() and j < i)  # duplicate: keep first
            for j, mj in enumerate(masks))
        if not contained:
            keep.append(rows[i])
    return keep


def detect(X, blind, abs_coords, report=None):
    if blind.nunique() <= 1:
        if report:
            report.writeln('No localized gaps: ' +
                           ('entire considered space is blind.' if blind.iloc[0]
                            else 'no blind points.') + '\n')
        return pd.DataFrame()

    tree = DecisionTreeClassifier(max_leaf_nodes=32, min_samples_leaf=0.01,
                                  class_weight='balanced', random_state=0)
    tree.fit(X, blind)
    feature = list(X.columns)
    observed = {f: (float(X[f].min()), float(X[f].max())) for f in feature}
    rows = []

    def walk(node, bounds):
        if int(tree.tree_.feature[node]) != int(_tree.TREE_UNDEFINED):
            f = feature[int(tree.tree_.feature[node])]
            thr = float(tree.tree_.threshold[node])
            left = dict(bounds); left[f] = (left[f][0], min(left[f][1], thr))
            right = dict(bounds); right[f] = (max(right[f][0], thr), right[f][1])
            walk(int(tree.tree_.children_left[node]), left)
            walk(int(tree.tree_.children_right[node]), right)
            return

        values = tree.tree_.value[node][0]
        confidence = values[1]/values.sum() if len(values) > 1 else 0.0
        if confidence <= 0.5:
            return
        relaxed, terms = {}, []
        for f, (lo, hi) in bounds.items():
            ob_lo, ob_hi = observed[f]
            span = ob_hi-ob_lo
            if span <= 0:
                continue
            inert_lo = not np.isfinite(lo) or (lo-ob_lo)/span <= 0.05
            inert_hi = not np.isfinite(hi) or (ob_hi-hi)/span <= 0.05
            rlo = -np.inf if inert_lo else lo
            rhi = np.inf if inert_hi else hi
            relaxed[f] = (rlo, rhi)
            if not inert_lo:
                label = _param_display.get(f, f)
                terms.append(f'{label} > {lo:.3g}')
            if not inert_hi:
                label = _param_display.get(f, f)
                terms.append(f'{label} ≤ {hi:.3g}')
        if not terms:
            return
        mask = pd.Series(True, index=X.index)
        for f, (lo, hi) in relaxed.items():
            if np.isfinite(lo):
                mask &= X[f] > lo
            if np.isfinite(hi):
                mask &= X[f] <= hi
        if not mask.any():
            return
        y = blind.to_numpy()[mask.to_numpy()]
        if y.mean() <= 0.5:
            return
        subabs = abs_coords[mask]
        envelope = '—'
        if len(subabs):
            envelope = (f"L ∈ [{subabs['L'].min():.2f}, {subabs['L'].max():.2f}] m; "
                        f"D ∈ [{subabs['D'].min():.2f}, {subabs['D'].max():.2f}] m; "
                        f"D_p ∈ [{subabs['D_p'].min()*1000:.1f},"
                        f" {subabs['D_p'].max()*1000:.1f}] mm")
        rows.append({'_size': float(mask.mean()), '_conf': float(y.mean()),
                     '_mask': mask.to_numpy(bool),
                     'Size': f'{mask.mean():.1%}', 'Confidence': f'{y.mean():.1%}',
                     'Blind Spot Ranges': ' AND '.join(_format_rule_latex(t)
                                                       for t in terms),
                     'Absolute Envelope': envelope})

    walk(0, {f: (-np.inf, np.inf) for f in feature})
    rows = _keep_maximal(rows)
    df = pd.DataFrame(rows)
    if not df.empty:
        df = df.sort_values(['_size', '_conf'], ascending=False)
        df = df.drop(columns=['_size', '_conf', '_mask'])
    if report:
        report.writeln('### 3.1 Blind-Spot Rules\n')
        if df.empty:
            report.writeln('No localized majority-blind hyperrectangle survived '
                           'the inert-bound and relaxed-region checks.\n')
        else:
            report.writeln(df.to_markdown(index=False))
            report.writeln('')
    return df


def run(all_outputs, report=None):
    X_full = all_outputs['X']
    geo = np.asarray(all_outputs['is_valid'], bool)
    V = all_outputs['V_champion']['ΔP'].to_numpy(float)
    X = X_full.loc[geo].copy()
    Vg = V[geo]
    # Paper coordinates: sampled L/D and Dp/D, not inverted source ratios.
    X['L/D'] = X['L']/X['D']
    X['D_p/D'] = X['D_p']/X['D']
    abs_coords = X[['L', 'D', 'D_p']].copy()
    X = X.drop(columns=['L', 'D', 'D_p'])
    blind = pd.Series(~np.isfinite(Vg) | (Vg < config.VALIDITY_THRESHOLD), index=X.index)
    if report:
        report.writeln('## 3. Gap Detection\n')
        report.writeln(f'Blind iff champion ΔP is absent or final validity '
                       f'$S_i<{config.VALIDITY_THRESHOLD}$. Considered points: '
                       f'{len(X)}; blind: {int(blind.sum())} '
                       f'({100*blind.mean():.1f}%).\n')
    df = detect(X, blind, abs_coords, report)
    if not df.empty:
        df.to_csv('data/csv/blind_spots.csv', index=False)
    all_outputs['blind_spots'] = df
    return all_outputs
