"""Single-output baseline + global/facility residual + validity surrogate."""
import copy
import os

import numpy as np
import pandas as pd
import torch
import torch.nn as nn

import config
from .console import ConsoleStep

torch.set_num_threads(max(1, min(4, os.cpu_count() or 1)))
_INPUT = [p['name'] for p in config.input_params]
_LOG = np.array([p['logScaling'] for p in config.input_params], bool)
_FLOOR = config.S_MIN_FLOORS['ΔP']


def _t(x):
    return torch.from_numpy(np.ascontiguousarray(x, np.float32))


def mlp(n_in, n_out=1):
    layers, d = [], n_in
    for h in config.NN_HIDDEN:
        layers += [nn.Linear(d, h), nn.Tanh()]
        d = h
    head = nn.Linear(d, n_out)
    nn.init.zeros_(head.weight)
    nn.init.zeros_(head.bias)
    return nn.Sequential(*layers, head)


class XTransform(nn.Module):
    def __init__(self):
        super().__init__()
        self.register_buffer('mean', torch.zeros(len(_INPUT)))
        self.register_buffer('std', torch.ones(len(_INPUT)))
        self.register_buffer('log', _t(_LOG.astype(np.float32)))

    def fit(self, X):
        Z = np.where(_LOG, np.log(np.maximum(X, 1e-12)), X)
        self.mean.copy_(_t(Z.mean(0)))
        self.std.copy_(_t(np.maximum(Z.std(0), 1e-8)))

    def forward(self, x):
        z = torch.where(self.log > 0, torch.log(torch.clamp(x, min=1e-12)), x)
        return (z-self.mean)/self.std


class YTransform(nn.Module):
    def __init__(self):
        super().__init__()
        self.y_ref = max(float(_FLOOR), 1.0)
        self.psi_med = 0.0
        self.s = 1.0

    def fit(self, y):
        y = np.asarray(y, float)
        y = y[np.isfinite(y)]
        if not len(y):
            return
        self.y_ref = max(float(np.quantile(np.abs(y), 0.1)), _FLOOR, 1e-12)
        psi = np.arcsinh(y/self.y_ref)
        self.psi_med = float(np.median(psi))
        self.s = max(1.4826*float(np.median(np.abs(psi-self.psi_med))), 0.01)

    def forward(self, y):
        return (torch.asinh(y/self.y_ref)-self.psi_med)/self.s

    def inverse(self, xi):
        # ΔP is nonnegative; preserve exact zero (asinh/sinh round-trip at 0).
        return torch.clamp(self.y_ref*torch.sinh(self.psi_med+self.s*xi), min=0.0)

class RTransform(nn.Module):
    def __init__(self):
        super().__init__()
        self.r_ref = max(float(_FLOOR), 1.0)
        self.s = 1.0

    def fit(self, r):
        r = np.asarray(r, float)
        r = r[np.isfinite(r)]
        if len(r):
            self.r_ref = max(float(np.quantile(np.abs(r), 0.1)), _FLOOR, 1e-12)
            psi = np.arcsinh(r/self.r_ref)
            self.s = max(1.4826*float(np.median(np.abs(psi))), 0.01)

    def forward(self, r):
        return torch.asinh(r/self.r_ref)/self.s

    def inverse(self, xi):
        return self.r_ref*torch.sinh(self.s*xi)


class ResidualNet(nn.Module):
    def __init__(self, n_facilities):
        super().__init__()
        self.global_net = mlp(len(_INPUT))
        self.facility_net = mlp(len(_INPUT)+config.NN_EMB_DIM)
        self.emb = nn.Embedding(n_facilities+1, config.NN_EMB_DIM)
        nn.init.zeros_(self.emb.weight)

    def forward(self, x, slot):
        e = self.emb(slot)
        return self.global_net(x)+self.facility_net(torch.cat([x, e], 1))


class Composite(nn.Module):
    def __init__(self, xt, yt, rt, baseline, residual, validity, lo, hi):
        super().__init__()
        self.xt, self.yt, self.rt = xt, yt, rt
        self.baseline = baseline
        self.res_global = residual.global_net
        self.validity = validity
        self.register_buffer('x_lo', _t(lo))
        self.register_buffer('x_hi', _t(hi))

    def forward(self, x_raw):
        x = self.xt(x_raw)
        yb = self.yt.inverse(self.baseline(x))
        y = torch.clamp(yb+self.rt.inverse(self.res_global(x)), min=0.0)
        p = torch.sigmoid(self.validity(x))
        inbox = ((x_raw >= self.x_lo) & (x_raw <= self.x_hi)).all(dim=1)
        return {'y': y, 'y_baseline': yb, 'p': p,
                'valid': inbox.unsqueeze(1) & (p > config.GATE_THRESHOLD)}


def _train(net, X, target, weight=None, epochs=None, val_frac=0.2, seed=0,
           return_info=False, split=None):
    """Weighted Huber training; target already transformed.

    8:2 train/validation design-row split per the method appendix; an explicit
    `split=(train_idx, val_idx)` overrides the random draw so several networks
    can share one partition."""
    n = len(X)
    if split is not None:
        idx_tr, idx_va = (np.asarray(a, int) for a in split)
    elif n < 8:
        idx_tr = np.arange(n)
        idx_va = np.arange(n)
    else:
        perm = np.random.default_rng(seed).permutation(n)
        nv = max(1, int(n*val_frac))
        idx_va, idx_tr = perm[:nv], perm[nv:]
        if not len(idx_tr):
            idx_tr, idx_va = perm[:-1], perm[-1:]
    xt, yt = _t(X[idx_tr]), _t(target[idx_tr])
    xv, yv = _t(X[idx_va]), _t(target[idx_va])
    if weight is None:
        wt = torch.ones(len(idx_tr))
        wv = torch.ones(len(idx_va))
    else:
        wt, wv = _t(weight[idx_tr]), _t(weight[idx_va])
    opt = torch.optim.Adam(net.parameters(), lr=config.NN_LR,
                           weight_decay=config.NN_WEIGHT_DECAY)
    best, best_state, bad = np.inf, None, 0
    epochs_run = 0
    stopped_by = 'epochs'
    epochs = config.NN_EPOCHS if epochs is None else epochs
    for epoch in range(epochs):
        epochs_run = epoch+1
        net.train()
        perm = torch.randperm(len(xt))
        for st in range(0, len(xt), config.NN_BATCH):
            ix = perm[st:st+config.NN_BATCH]
            opt.zero_grad()
            pred = net(xt[ix])
            loss = (nn.functional.huber_loss(pred, yt[ix], reduction='none', delta=0.5)
                    * wt[ix][:, None]).sum()/torch.clamp(wt[ix].sum(), min=1e-6)
            loss.backward()
            opt.step()
        net.eval()
        with torch.no_grad():
            pv = net(xv)
            val = (nn.functional.huber_loss(pv, yv, reduction='none', delta=0.5)*wv[:, None]).sum()
            val = float(val/max(float(wv.sum()), 1e-6))
        tol = 0.0 if not np.isfinite(best) else max(1e-8, 1e-4*abs(best))
        if val < best-tol:
            best, bad = val, 0
            best_state = copy.deepcopy(net.state_dict())
        else:
            bad += 1
            if bad >= config.NN_PATIENCE:
                stopped_by = 'patience'
                break
    if best_state is not None:
        net.load_state_dict(best_state)
    if return_info:
        return {'best_val': best, 'epochs': epochs_run, 'stopped_by': stopped_by,
                'idx_train': idx_tr, 'idx_val': idx_va}
    return best


def _metrics(y_true, y_pred):
    y_true, y_pred = np.asarray(y_true, float), np.asarray(y_pred, float)
    ok = np.isfinite(y_true) & np.isfinite(y_pred)
    if not ok.any():
        return {'n': 0, 'mare': None, 'med_rel': None}
    denom = np.maximum(np.abs(y_true[ok]), _FLOOR)
    rel = np.abs(y_pred[ok]-y_true[ok])/denom
    return {'n': int(ok.sum()), 'mare': float(rel.mean()),
            'med_rel': float(np.median(rel))}


def _gbm_floor(X, y):
    """Five-fold GBM achievability floor (median relative error), or None."""
    if len(y) < config.MODEL_DIAG_MIN_SPLIT_N:
        return None
    from sklearn.ensemble import HistGradientBoostingRegressor
    from sklearn.model_selection import KFold
    pred = np.full(len(y), np.nan)
    kf = KFold(n_splits=5, shuffle=True, random_state=20261212)
    for tr, va in kf.split(X):
        model = HistGradientBoostingRegressor(max_iter=200, learning_rate=0.08,
                                              max_leaf_nodes=15, random_state=0)
        scale = max(float(np.quantile(np.abs(y[tr]), .1)), _FLOOR)
        target = np.arcsinh(y[tr]/scale)
        model.fit(X[tr], target)
        pred[va] = np.sinh(model.predict(X[va]))*scale
    return _metrics(y, pred)['med_rel']


def _facility_split(layer, seed=20261212):
    nf = len(layer.facility_ids)
    rng = np.random.default_rng(seed)
    perm = rng.permutation(nf)
    if nf == 1:
        return set(perm), set(), set()
    if nf == 2:
        return {perm[0]}, set(), {perm[1]}
    nv = 1 if nf < 6 else max(1, int(0.1*nf))
    nt = 1
    test = set(perm[:nt]); val = set(perm[nt:nt+nv])
    train = set(perm[nt+nv:])
    if not train:
        train = set(perm[nt+nv-1:nt+nv])
        val = val-train
    return train, val, test


def _decay_closeness(X_design, X_exp):
    """Closeness g in [0, 1] of each design row to the nearest experimental
    row: exp(-min_e sum_j d_j^2), with d_j the per-input deviation divided by
    its band (relative for RESIDUAL_DECAY_RELATIVE inputs, else absolute).
    Also returns the share of design rows within one band of some experimental
    row, per input."""
    band = np.array([config.RESIDUAL_DECAY_BAND[c] for c in _INPUT])
    rel = np.array([c in config.RESIDUAL_DECAY_RELATIVE for c in _INPUT])
    X_design, X_exp = np.asarray(X_design, float), np.asarray(X_exp, float)
    g = np.zeros(len(X_design))
    d2 = np.zeros((len(X_design), len(_INPUT)))
    for a in range(0, len(X_design), 500):
        x = X_design[a:a+500]
        ratio = np.log(np.maximum(x[:, None, :], 1e-12)/np.maximum(X_exp[None], 1e-12))
        dev = np.abs(np.where(rel, ratio, x[:, None, :]-X_exp[None]))/band
        s = dev**2
        g[a:a+500] = np.exp(-s.sum(2).min(1))
        d2[a:a+500] = s.min(1)
    reach = {c: float(np.mean(d2[:, j] < 1)) for j, c in enumerate(_INPUT)}
    return g, reach


def _zero_target_weight(g, measured_weight):
    """Weight of each design row as a zero-correction target: proportional to
    its distance factor 1-g, with total RESIDUAL_ZERO_FAR_WEIGHT x measured
    weight."""
    far = 1.0-g
    if far.sum() <= 0:
        return np.zeros_like(g)
    total = config.RESIDUAL_ZERO_FAR_WEIGHT*measured_weight
    return far*(total/far.sum())


def _composite_deviation_chart(src_dev):
    """Median exported-composite deviation per experimental source."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    image_dir = os.path.join(config.REPORTS_DIR, 'report_images')
    os.makedirs(image_dir, exist_ok=True)
    rows = sorted(src_dev, key=lambda r: -r['med_dev'])
    labels = [r['dataset'] for r in rows]
    vals = [100*r['med_dev'] for r in rows]
    colors = {'train': '#4a7fb5', 'validation': '#d8a13a', 'test': '#5aa469'}
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(range(len(labels)), vals,
           color=[colors.get(r['split'], 'gray') for r in rows])
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=30, ha='right', fontsize=8)
    ax.set_ylabel('median |composite − data| / max(|data|, 5 Pa) [%]')
    ax.legend(handles=[Patch(color=c, label=s) for s, c in colors.items()],
              fontsize=8)
    fig.tight_layout()
    path = os.path.join(image_dir, 'composite_deviation_by_source.png')
    fig.savefig(path, dpi=140)
    plt.close(fig)


def _validity_weight(p_target, v_final):
    """Training weight w_i = w_class * w_boundary * w_HC of the validity NN
    (method appendix, eq. for w_i). Blind rows carry v_final = 0."""
    pos = p_target > 0.5
    n, n_pos = len(p_target), int(pos.sum())
    w_class = np.where(pos, n/(2*n_pos), n/(2*(n-n_pos)))
    w_boundary = 1.0+np.exp(-50.0*(p_target-0.5)**2)
    w_hc = 1.0+2.0*(v_final < config.VALIDITY_THRESHOLD)
    return w_class*w_boundary*w_hc


def run(all_outputs, report=None):
    # Deterministic NN stage: network init, batch order and data shuffles all
    # draw from this generator; numpy rngs are seeded at their call sites.
    torch.manual_seed(20261212)
    Xdf = all_outputs['X']
    geo = np.asarray(all_outputs['is_valid'], bool)
    y = all_outputs['Y_champion']['ΔP'].to_numpy(float)
    v = all_outputs['V_champion']['ΔP'].to_numpy(float)
    vpre = all_outputs['V_champion_phys']['ΔP'].to_numpy(float)
    use = geo & np.isfinite(y) & np.isfinite(v)
    if use.sum() < 8:
        raise RuntimeError(f'NN training requires ≥8 champion rows, got {use.sum()}; '
                           'increase --sobol or relax model failures')
    X = Xdf.reindex(columns=_INPUT).to_numpy(float)[use]
    y, v, vpre = y[use], v[use], vpre[use]
    vpre = np.where(np.isfinite(vpre), np.maximum(vpre, 0), 0)
    # Baseline weights: point-wise physics score, before global model multipliers.
    base_w = np.clip(vpre, 0, 1)
    if base_w.sum() < 1e-6:
        base_w = np.ones_like(y)

    xt = XTransform(); xt.fit(X)
    yt = YTransform(); yt.fit(y)
    yxi = yt.forward(_t(y[:, None])).numpy()

    # Shared 8:2 design-row partition over all considered rows; baseline and
    # validity networks keep the same split (method appendix).
    n_geo = int(geo.sum())
    gperm = np.random.default_rng(11).permutation(n_geo)
    n_val = max(1, int(n_geo*0.2))
    geo_split = (gperm[n_val:], gperm[:n_val])
    champ_pos = np.flatnonzero(use[geo])
    in_tr_geo = np.zeros(n_geo, bool)
    in_tr_geo[geo_split[0]] = True
    base_split = (np.flatnonzero(in_tr_geo[champ_pos]),
                  np.flatnonzero(~in_tr_geo[champ_pos]))

    with ConsoleStep('Training baseline ΔP network'):
        baseline = mlp(len(_INPUT))
        base_info = _train(baseline, xt(_t(X)).numpy(), yxi, base_w, seed=11,
                           return_info=True, split=base_split)

    # Experimental residual rows: baseline frozen; global + facility branch.
    layer = all_outputs.get('exp_layer')
    train_f, val_f, test_f = (set(), set(), set())
    residual = ResidualNet(0)
    rt = RTransform()
    exp_metrics = {}
    res_info = None
    prod_epochs = None
    decay_info = None
    if layer is not None and len(layer.datasets):
        # Leakage guard for the global production residual: exclude every
        # dataset barred for at least one champion model (direct fit, same
        # facility sibling, directly validated CFD proxy).
        from src.experimental_data import leakage_excluded_dataset_mask
        union_excluded = np.zeros(len(layer.datasets), bool)
        for name in all_outputs['model_names'].values():
            union_excluded |= leakage_excluded_dataset_mask(
                layer.datasets, [name+'pressure'])
        leakage_allowed = ~union_excluded[layer.ds_idx]
        # Zero-correction prior on the considered design space.
        w_real = layer.point_validity()
        Xd = Xdf.reindex(columns=_INPUT).to_numpy(float)[geo]
        g, reach = _decay_closeness(Xd, layer.X[leakage_allowed])
        w_zero_all = _zero_target_weight(g, w_real[leakage_allowed].sum())
        # Rows with a negligible total weight are left out of training.
        use_zero = w_zero_all.sum() > 1e-9*w_real[leakage_allowed].sum()
        X_zero = Xd if use_zero else np.empty((0, len(_INPUT)))
        w_zero = w_zero_all if use_zero else np.empty(0)
        decay_info = {'coverage': float(g.mean()), 'reach': reach,
                      'n_design': int(len(Xd)), 'n_zero': int(len(X_zero)),
                      'zero_weight': float(w_zero.sum()),
                      'measured_weight': float(w_real[leakage_allowed].sum())}
        train_f, val_f, test_f = _facility_split(layer)
        fac_of_point = layer.facility_idx
        train_mask = (np.array([f in train_f for f in fac_of_point]) &
                      leakage_allowed)
        if not train_mask.any():
            train_mask = leakage_allowed.copy()
        if not train_mask.any():
            train_mask = np.zeros(len(fac_of_point), bool)
        with torch.no_grad():
            base_exp = yt.inverse(baseline(xt(_t(layer.X)))).numpy().ravel()
        residual_target = layer.Y[:, 0]-base_exp
        rt.fit(residual_target[train_mask])
        slots = np.zeros(len(fac_of_point), int)
        train_ids = sorted(set(fac_of_point[train_mask]))
        slot_map = {f: j+1 for j, f in enumerate(train_ids)}
        for i, f in enumerate(fac_of_point):
            slots[i] = slot_map.get(f, 0)
        # Train global/facility residual on training facilities only for the
        # transfer diagnostic; production refit below uses all facilities.
        residual = ResidualNet(len(train_ids))
        rxi = rt.forward(_t(residual_target[:, None])).numpy()
        Xexp = layer.X
        if not train_mask.any():
            # No admissible residual evidence for any champion model.
            residual_prod = ResidualNet(0)
            residual.global_net.load_state_dict(residual_prod.global_net.state_dict())
            exp_metrics['skipped'] = {'reason': 'all experimental data leakage-barred'}
        else:
            opt = torch.optim.Adam(residual.parameters(), lr=config.NN_LR,
                                   weight_decay=config.NN_WEIGHT_DECAY)
            tx = _t(np.vstack([Xexp[train_mask], X_zero]))
            # Zero-target rows sit in facility slot 0 and target zero residual.
            tr = _t(np.concatenate([rxi[train_mask], np.zeros((len(X_zero), 1))]))
            ts = _t(np.concatenate([slots[train_mask], np.zeros(len(X_zero), int)]))
            ew = _t(np.concatenate([w_real[train_mask], w_zero]))
            # Early stopping on held-out facility rows; falls back to the
            # training loss when no facility is held out.
            stop_mask = np.array([f in val_f for f in fac_of_point])
            stop_on_val = bool(stop_mask.any())
            if not stop_on_val:
                stop_mask = np.array([f in test_f for f in fac_of_point])
            stop_x = _t(Xexp[stop_mask])
            stop_slots = _t(slots[stop_mask]).long()
            stop_t = _t(rxi[stop_mask])
            stop_w = _t(w_real[stop_mask])
            res_info = {'best_val': None, 'epochs': 0, 'stopped_by': 'epochs',
                        'stop_on': 'val facility' if stop_on_val
                        else ('test facility' if stop_mask.any() else 'train loss')}
            best, bad, best_state = np.inf, 0, None
            with ConsoleStep('Training residual ΔP network'):
                for epoch in range(config.NN_EPOCHS):
                    res_info['epochs'] = epoch+1
                    residual.train(); opt.zero_grad()
                    pred = residual(xt(tx), ts.long())
                    loss = (nn.functional.huber_loss(pred, tr, reduction='none')*ew[:, None]).sum()/max(
                        float(ew.sum()), 1e-6)
                    loss.backward(); opt.step()
                    residual.eval()
                    with torch.no_grad():
                        if stop_mask.any():
                            pv = residual(xt(stop_x), stop_slots)
                            val_loss = float((nn.functional.huber_loss(
                                pv, stop_t, reduction='none')*stop_w[:, None]).sum()
                                / max(float(stop_w.sum()), 1e-6))
                        else:
                            val_loss = float(loss.detach())
                    if val_loss < best-1e-5:
                        best, bad, best_state = val_loss, 0, copy.deepcopy(residual.state_dict())
                    else:
                        bad += 1
                        if bad >= config.NN_PATIENCE:
                            res_info['stopped_by'] = 'patience'
                            break
                res_info['best_val'] = best
                if best_state:
                    residual.load_state_dict(best_state)

            with torch.no_grad():
                corr = rt.inverse(residual.global_net(xt(_t(Xexp)))).numpy().ravel()
            for label, fset in (('train', train_f), ('validation', val_f), ('test', test_f)):
                mask = np.array([f in fset for f in fac_of_point])
                if mask.any():
                    exp_metrics[label] = _metrics(layer.Y[mask, 0], base_exp[mask]+corr[mask])
                    exp_metrics[label]['baseline'] = _metrics(layer.Y[mask, 0], base_exp[mask])

            # Production: global residual only, restricted to leakage-allowed
            # rows. Facility embeddings are training-only and not exported.
            residual_prod = ResidualNet(0)
            opt = torch.optim.Adam(residual_prod.parameters(), lr=config.NN_LR,
                                   weight_decay=config.NN_WEIGHT_DECAY)
            tx = _t(np.vstack([Xexp[leakage_allowed], X_zero]))
            tr = _t(np.concatenate([rxi[leakage_allowed], np.zeros((len(X_zero), 1))]))
            ew = _t(np.concatenate([w_real[leakage_allowed], w_zero]))
            prod_epochs = max(80, config.NN_EPOCHS//2)
            with ConsoleStep('Refitting residual ΔP network (production)'):
                for epoch in range(prod_epochs):
                    residual_prod.train(); opt.zero_grad()
                    pred = residual_prod.global_net(xt(tx))
                    loss = (nn.functional.huber_loss(pred, tr, reduction='none')*ew[:, None]).sum()/max(
                        float(ew.sum()), 1e-6)
                    loss.backward(); opt.step()
            residual.global_net.load_state_dict(residual_prod.global_net.state_dict())

            # Exported-composite deviation at each experimental source.
            with torch.no_grad():
                corr_prod = rt.inverse(residual.global_net(xt(_t(Xexp)))).numpy().ravel()
            comp_exp = np.maximum(base_exp + corr_prod, 0.0)
            y_all = layer.Y[:, 0]
            relc_exp = np.abs(comp_exp - y_all)/np.maximum(np.abs(y_all), _FLOOR)
            src_dev = []
            for j, dset in enumerate(layer.datasets):
                m = layer.ds_idx == j
                if m.any():
                    f = layer.ds_facility[j]
                    split = ('test' if f in test_f else 'validation' if f in val_f
                             else 'train')
                    src_dev.append({'dataset': dset.dataset_id, 'n': int(m.sum()),
                                    'split': split,
                                    'med_dev': float(np.median(relc_exp[m]))})
            exp_metrics['src_dev'] = src_dev
    else:
        rt.fit(np.zeros(1))

    # Validity network on champion field; absent rows are explicit zero targets.
    Xv = Xdf.reindex(columns=_INPUT).to_numpy(float)[geo]
    Vv = v.copy()
    # Align Vv to all geo rows (use subset positions).
    Vfull = all_outputs['V_champion']['ΔP'].to_numpy(float)[geo]
    y_valid = np.where(np.isfinite(Vfull), np.clip(Vfull, 0, 1), 0.0)
    p_target = np.clip(1/(1+np.exp(-(y_valid-config.VALIDITY_THRESHOLD)/
                                     config.VALIDITY_SIGMOID_SCALE)),
                       *config.VALIDITY_P_CLIP)
    # Blind zeros must remain zero rather than the lower sigmoid clip.
    p_target[~np.isfinite(Vfull)] = 0.0
    validity = mlp(len(_INPUT))
    with ConsoleStep('Training validity ΔP network'):
        val_info = _train(validity, xt(_t(Xv)).numpy(), p_target[:, None],
                          _validity_weight(p_target, y_valid), seed=23,
                          return_info=True, split=geo_split)

    # Conservative box from the considered design envelope.
    lo = np.array([Xdf[c].to_numpy()[geo].min() for c in _INPUT])
    hi = np.array([Xdf[c].to_numpy()[geo].max() for c in _INPUT])
    composite = Composite(xt, yt, rt, baseline, residual, validity, lo, hi)
    os.makedirs(config.NN_MODELS_DIR, exist_ok=True)
    path = os.path.join(config.NN_MODELS_DIR, 'production_composite.pt2')
    composite.eval()
    example = (torch.zeros(2, len(_INPUT)),)
    try:
        prog = torch.export.export(composite, example,
                                   dynamic_shapes=({0: torch.export.Dim('n', min=1)},))
        torch.export.save(prog, path)
        export_kind = 'torch.export'
    except Exception as exc:
        raise RuntimeError(f'torch.export failed: {exc}') from exc

    # Round-trip and batch invariance.
    if path.endswith('.pt2'):
        loaded = torch.export.load(path).module()
    else:
        loaded = torch.jit.load(path)
    with torch.no_grad():
        out1 = loaded(_t(X[:1]))
        outn = loaded(_t(X[:min(32, len(X))]))
        diff = np.abs(outn['y'].numpy()[:1]-out1['y'].numpy()[0])
        denom = np.maximum(np.abs(out1['y'].numpy()[0]), _FLOOR)
        maxdiff = float(np.max(diff/denom))
    if not np.isfinite(outn['y'].numpy()).all():
        raise RuntimeError('exported model produced non-finite ΔP')
    if maxdiff > config.MODEL_DIAG_BATCH_TOL:
        raise RuntimeError(f'exported batch relative mismatch: {maxdiff}')

    train_pred = yt.inverse(baseline(xt(_t(X)))).detach().numpy().ravel()
    base_metrics = _metrics(y, train_pred)
    split_metrics = {}
    with torch.no_grad():
        pred_all = yt.inverse(baseline(xt(_t(X)))).numpy().ravel()
    for label, key in (('train', 'idx_train'), ('val', 'idx_val')):
        ix = base_info[key]
        if len(ix):
            split_metrics[label] = _metrics(y[ix], pred_all[ix])

    # Validity fractional metrics on the train/val design-point splits. The
    # served gate (p > 0.5) is diagnosed separately in §4.6 against the
    # champion-validity labels over the whole considered space.
    with torch.no_grad():
        p_all = torch.sigmoid(validity(xt(_t(Xv)))).numpy().ravel()
    flag = p_all >= config.GATE_THRESHOLD
    lab = np.isfinite(Vfull) & (Vfull >= config.VALIDITY_THRESHOLD)
    tp = int(np.sum(flag & lab))
    gate_stats = {'n_flag': int(flag.sum()), 'n_cons': int(lab.size),
                  'precision': tp/max(int(np.sum(flag)), 1),
                  'recall': tp/max(int(lab.sum()), 1),
                  'champ_share': float(lab.mean())}
    validity_metrics = {}
    for label, key in (('train', 'idx_train'), ('val', 'idx_val')):
        ix = val_info[key]
        if not len(ix):
            continue
        p, target = p_all[ix], p_target[ix]
        validity_metrics[label] = {
            'n': len(ix),
            'mae': float(np.mean(np.abs(p-target))),
            'base_mae': float(np.mean(np.abs(target))),
            'brier': float(np.mean((p-target)**2)),
            'base_brier': float(np.mean(target**2)),
        }

    # Post-export physicality / box gate / envelope diagnostics.
    with torch.no_grad():
        whole = loaded(_t(Xdf.reindex(columns=_INPUT).to_numpy(float)))
        yw = whole['y'].numpy().ravel()
        y_base_w = whole['y_baseline'].numpy().ravel()
        pw = whole['p'].numpy().ravel()
        validw = whole['valid'].numpy().ravel()
        envelope = [float(np.nanmin(yw)), float(np.nanmax(yw))]
        gated = yw[validw[:, 0]] if validw.ndim == 2 else yw[validw]
        out_box = Xdf.reindex(columns=_INPUT).to_numpy(float)[0:1].copy()
        out_box[0, _INPUT.index('D')] = 1e6
        box_out = loaded(_t(out_box))
        box_gate_ok = not bool(box_out['valid'].numpy().ravel()[0])
        p_ok = bool(np.isfinite(pw).all() and pw.min() >= 0 and pw.max() <= 1)
        finite_ok = bool(np.isfinite(yw).all())
        gated_nonnegative = bool(not len(gated) or gated.min() >= -config.HARD_DP_TOL_PA)
    export_checks = {'finite': finite_ok, 'p_range': p_ok,
                     'box_gate': box_gate_ok, 'gated_nonnegative': gated_nonnegative,
                     'envelope': envelope,
                     'gated_range': [float(gated.min()), float(gated.max())] if len(gated) else None,
                     'n_gated': int(len(gated))}
    if not all([finite_ok, p_ok, box_gate_ok, gated_nonnegative]):
        raise RuntimeError(f'exported model failed physical/gate checks: {export_checks}')

    gbm_floor = _gbm_floor(X, y)
    if gbm_floor is not None:
        base_metrics['gbm_cv_med_rel'] = gbm_floor
    if report:
        report.writeln('## 4. NN Surrogate\n')
        report.writeln('### 4.1 Baseline NN\n')
        report.writeln('Single-output weighted-Huber surrogate of champion $\\Delta P$. '
                       'Errors use $|\\hat y-y|/\\max(|y|,5\\,\\mathrm{Pa})$; '
                       '8:2 train/validation design-point split, shared with the validity '
                       'NN; not facility holdouts.\n')
        report.writeln('| Split | n | MARE | median rel. | median gain vs train |')
        report.writeln('|---|---:|---:|---:|---:|')
        for label in ('train', 'val'):
            if label in split_metrics:
                m = split_metrics[label]
                gain = (m['med_rel']/split_metrics['train']['med_rel']-1
                        if label != 'train' and split_metrics['train']['med_rel'] else 0)
                report.writeln(f"| {label} | {m['n']} | {m['mare']:.3f} | "
                               f"{m['med_rel']:.3f} | {gain:+.1%} |")
        report.writeln(f"\nOptimization: **{base_info['epochs']} epochs**, best validation "
                       f"Huber={base_info['best_val']:.5g}, stopped by "
                       f"**{base_info['stopped_by']}** (patience={config.NN_PATIENCE}).\n")

        report.writeln('### 4.2 Experimental residual NN\n')
        if exp_metrics:
            if 'skipped' in exp_metrics:
                report.writeln(f"Skipped: {exp_metrics['skipped']['reason']}.\n")
            else:
                report.writeln('Global + facility-specific residual trained on experimental points; '
                               'facility embeddings are excluded from production export.\n')
                if res_info:
                    report.writeln(f"Optimization: **{res_info['epochs']} epochs**, best "
                                   f"{res_info['stop_on']} Huber={res_info['best_val']:.5g}, "
                                   f"stopped by **{res_info['stopped_by']}** "
                                   f"(patience={config.NN_PATIENCE}). Exported refit: "
                                   f"{prod_epochs} epochs on all leakage-admitted points, "
                                   "no early stopping.\n")
                report.writeln('| Split | Facilities | N | Baseline MARE | Composite MARE | Composite median rel |')
                report.writeln('|---|---:|---:|---:|---:|---:|')
                for label in ('train', 'validation', 'test'):
                    if label in exp_metrics:
                        m = exp_metrics[label]
                        b = m['baseline']
                        nf = {'train': train_f, 'validation': val_f, 'test': test_f}[label]
                        report.writeln(f"| {label} | {len(nf)} | {m['n']} | "
                                       f"{b['mare']:.3f} | {m['mare']:.3f} | {m['med_rel']:.3f} |")
                if 'test' not in exp_metrics:
                    report.writeln('\n*Facility-held-out test unavailable: fewer than two '
                                   'independent facilities in this corpus.*')
                report.writeln('\nTrain/validation/test here are facility groups where available. '
                               'Metrics on training facilities are fit diagnostics. Full '
                               'train-only global-score recomputation for held-out facility '
                               'evaluation is not implemented.\n')
        else:
            report.writeln('No experimental residual points; global correction remains at its zero '
                           'initialization and baseline/validity networks only are used.\n')
        report.writeln('\nCorrection on valid design points, |composite − baseline| / '
                            'max(|baseline|, 5 Pa):\n')
        report.writeln('| Share of valid points corrected by more than | 5% | 20% | 50% | median |')
        report.writeln('|---|---:|---:|---:|---:|')
        relc = np.abs(yw-y_base_w)/np.maximum(np.abs(y_base_w), _FLOOR)
        vm = validw.ravel().astype(bool)
        report.writeln('| | ' + ' | '.join(f'{np.mean(relc[vm] > t):.1%}' for t in (.05, .2, .5))
                       + f' | {np.median(relc[vm]):.1%} |\n')
        if exp_metrics.get('src_dev'):
            _composite_deviation_chart(exp_metrics['src_dev'])
            report.writeln('Median deviation of the exported composite from the '
                           'experimental data, per source (bar color = facility '
                           'split):\n')
            report.writeln('| Source | n | Split | Median deviation |')
            report.writeln('|---|---:|---|---:|')
            for r in sorted(exp_metrics['src_dev'], key=lambda r: -r['med_dev']):
                report.writeln(f"| {r['dataset']} | {r['n']} | {r['split']} | "
                               f"{r['med_dev']:.1%} |")
            report.writeln('\n![Composite deviation by source]'
                           '(report_images/composite_deviation_by_source.png)\n')

        report.writeln('### 4.4 Validity NN\n')
        report.writeln('Targets are soft validity scores around '
                       f'$\\tau={config.VALIDITY_THRESHOLD}$; blind points target zero. '
                       'The fractional field $p\\in[0,1]$ is the primary output of the '
                       'network; `base_mae`/`base_brier` are the zero-predictor '
                       'baselines. The served boolean gate ($p>0.5$) is diagnosed '
                       'separately in §4.6.\n')
        report.writeln('| Split | n | MAE | base_mae | Brier | base_brier |')
        report.writeln('|---|---:|---:|---:|---:|---:|')
        for label, m in validity_metrics.items():
            report.writeln(f"| {label} | {m['n']} | {m['mae']:.4f} | "
                           f"{m['base_mae']:.4f} | {m['brier']:.4f} | {m['base_brier']:.4f} |")
        report.writeln('**Columns**: `MAE` — mean $|p-p^\\text{target}|$ over the '
                       'split\'s design points, the fractional-validity error; '
                       '`base_mae` — mean $p^\\text{target}$ of the zero predictor '
                       '(predicting $p=0$ everywhere); `Brier` — mean squared error '
                       'against the soft target; `base_brier` — the same for the zero '
                       'predictor. Lower is better for all columns.\n')
        report.writeln(f"Each predicted point carries a binary flag "
                       f"`valid = in-box & (p > {config.GATE_THRESHOLD})`. \"Valid\" "
                       f"means: the point lies inside the considered design envelope, "
                       f"and the validity network — with "
                       f"{100*gate_stats['precision']:.1f}% precision — locates it "
                       f"within the region where a champion correlation exists and "
                       f"passed cross-validation ({100*gate_stats['n_flag']/max(gate_stats['n_cons'],1):.1f}% "
                       f"of the space at threshold $p \\ge {config.GATE_THRESHOLD}$, vs "
                       f"{100*gate_stats['champ_share']:.1f}% true champion coverage). "
                       f"\"Invalid\" means the point is outside that region or outside "
                       f"the envelope. The flag certifies the provenance of the "
                       f"prediction, not its accuracy.\n")
        report.writeln(f"\nOptimization: {val_info['epochs']} epochs, stopped by "
                       f"{val_info['stopped_by']}.\n")

        report.writeln('### 4.6 Production diagnostics\n')
        report.writeln(f"Exported and reloaded `{path}` ({export_kind}); "
                       f"batch-1 vs batch-N max relative difference {maxdiff:.2g}.\n")
        report.writeln('| Hard check | Result | Detail |')
        report.writeln('|---|---|---|')
        report.writeln(f"| finite whole-space forward | {'PASS' if finite_ok else 'FAIL'} | "
                       f"range [{export_checks['envelope'][0]:.3g}, "
                       f"{export_checks['envelope'][1]:.3g}] Pa |")
        report.writeln(f"| p in [0,1] | {'PASS' if p_ok else 'FAIL'} | min/max "
                       f"{float(pw.min()):.3g}/{float(pw.max()):.3g} |")
        report.writeln(f"| out-of-box gate | {'PASS' if box_gate_ok else 'FAIL'} | "
                       'D=1e6 m → invalid |')
        report.writeln(f"| served gate (p>{config.GATE_THRESHOLD}) vs champion labels | info | "
                       f"flag opens {gate_stats['n_flag']}/{gate_stats['n_cons']} "
                       f"considered points ({100*gate_stats['n_flag']/max(gate_stats['n_cons'],1):.1f}); "
                       f"precision {gate_stats['precision']:.3f}, "
                       f"recall {gate_stats['recall']:.3f} "
                       f"(champion share {100*gate_stats['champ_share']:.1f}%) |")
        gr = export_checks['gated_range']
        report.writeln(f"| gated ΔP nonnegative | {'PASS' if gated_nonnegative else 'FAIL'} | "
                       f"n={export_checks['n_gated']}, "
                       f"range {gr if gr is None else [round(x, 4) for x in gr]} |")
        report.writeln('')
        if gbm_floor is not None and gbm_floor > 0:
            # Fair comparison: GBM is out-of-fold; NN side uses the untouched
            # validation holdout (early stopping saw it only through the loss).
            eval_label = 'val' if 'val' in split_metrics else 'train'
            nn_med = split_metrics[eval_label]['med_rel']
            ratio = nn_med/gbm_floor
            report.writeln(f'GBM 5-fold out-of-fold floor: median rel={gbm_floor:.3f}. '
                           f'NN {eval_label} median rel={nn_med:.3f}; ratio={ratio:.2f} '
                           f'(alarm >{config.MODEL_DIAG_FLOOR_RATIO_ALARM:g}, '
                           f'fail >{config.MODEL_DIAG_FLOOR_RATIO_FAIL:g}; advisory). '
                           f'NN/floor comparison uses **{eval_label}**, not in-sample train error.\n')

    all_outputs['nn_metrics'] = {'baseline': base_metrics,
                                 'baseline_splits': split_metrics,
                                 'validity_splits': validity_metrics,
                                 'gate_stats': gate_stats,
                                 'export_checks': export_checks,
                                 'training': {'baseline': base_info, 'validity': val_info},
                                 'experimental': exp_metrics,
                                 'model_path': path, 'batch_diff': maxdiff}
    return all_outputs
