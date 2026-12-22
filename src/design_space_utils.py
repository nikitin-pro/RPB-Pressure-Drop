"""Sobol design generation and the single dry model-call context."""
import warnings

import numpy as np
import pandas as pd
from scipy.stats import qmc

import config


def expand_design(sample):
    """Map a [0,1]^6 Sobol sample to physical columns and apply geo bounds."""
    sample = np.asarray(sample, dtype=float)
    X = pd.DataFrame()
    for i, p in enumerate(config.input_params):
        xi = sample[:, i]
        if p['type'] == 'independent':
            lo, hi = p['range']
            if p['logScaling']:
                X[p['name']] = 10 ** (np.log10(lo) + xi * (np.log10(hi) - np.log10(lo)))
            else:
                X[p['name']] = lo + xi * (hi - lo)
        else:
            base = X[p['base']].to_numpy()
            lo, hi = p['ratio_range']
            if p['logScaling']:
                ratio = 10 ** (np.log10(lo) + xi * (np.log10(hi) - np.log10(lo)))
            else:
                ratio = lo + xi * (hi - lo)
            X[p['name']] = base * ratio

    valid = np.ones(len(X), dtype=bool)
    for name, (lo, hi) in config.GEOMETRIC_BOUNDS.items():
        valid &= X[name].to_numpy() >= lo
        valid &= X[name].to_numpy() <= hi
    return X, valid


def generate_design_space(m):
    sampler = qmc.Sobol(d=len(config.input_params), scramble=True,
                        seed=config.SOBOL_SEED)
    sample = sampler.random_base2(m=int(m))
    # Do NOT min–max normalize: scrambled Sobol coordinates are already in
    # [0,1], and normalization would destroy nesting across m increments.
    X, is_valid = expand_design(sample)
    data_map = dry_context(X)
    return X, data_map, is_valid


def dry_context(X):
    """All legacy kwargs accepted by pressure correlations, fixed dry state."""
    X = pd.DataFrame(X)
    dm = {c: np.asarray(X[c], dtype=float) for c in X.columns}
    eps = dm['ε']
    dp = dm['D_p']
    phi = dm['phi_s']
    u = dm['U_s_G_in']
    rho = np.full_like(eps, config.RHO_REF)
    mu = np.full_like(eps, config.MU_REF)
    ap = 6.0 * (1.0 - eps) / np.maximum(phi * dp, 1e-12)
    rep = rho * u * dp / mu
    dm.update({
        'a_p': ap,
        'Re_p': rep,
        'Re_m': rep / np.maximum(1.0 - eps, 1e-6),
        'Re_G': rep,
        'U_s_G_avg': u,
        'ρ_G_avg': rho,
        'μ_G_avg': mu,
        'ρ_G_in': rho,
        'μ_G_in': mu,
        'T_G_avg': np.full_like(eps, config.DRY_LIQUID_TEMP_C),
        'T_G_in': np.full_like(eps, config.DRY_LIQUID_TEMP_C),
        'P_in': np.full_like(eps, config.P_ATM),
        'ε_eff': eps,
        'ε_L': np.zeros_like(eps),
        'a_eff': ap,
        'R_L__G': np.zeros_like(eps),
        'U_s_L_avg': np.zeros_like(eps),
        'Re_L': np.zeros_like(eps),
        'Fr_L': np.zeros_like(eps),
        'We_L': np.zeros_like(eps),
        'ρ_L_avg': np.full_like(eps, 997.0),
        'μ_L_avg': np.full_like(eps, 8.9e-4),
        'd_L_avg': np.full_like(eps, 1e-9),
        'σ_L_avg': np.full_like(eps, 0.072),
        'T_L_avg': np.full_like(eps, config.DRY_LIQUID_TEMP_C),
        'T_L_in': np.full_like(eps, config.DRY_LIQUID_TEMP_C),
        'σ_p': np.full_like(eps, config.DRY_SURFACE_TENSION),
        'd_G_avg': np.full_like(eps, 2.0e-5),
        'Pr_G': np.full_like(eps, 0.71),
        'Sc_G': np.full_like(eps, 0.6),
    })
    return dm


def compressibility_correct(dp_incompr, p_out=config.P_ATM):
    """Isothermal Darcy correction for outlet pressure p_out.

    ``dp_incompr = (p_in**2 - p_out**2) / (2*p_out)`` is the incompressible
    loss expressed at outlet conditions.
    """
    dp = np.asarray(dp_incompr, dtype=float)
    if not config.COMPRESSIBILITY_ENABLED:
        return dp
    return p_out * (np.sqrt(1.0 + 2.0 * dp / p_out) - 1.0)


def incompressible_loss(dp_physical, p_out):
    """Inverse of :func:`compressibility_correct` at outlet pressure p_out."""
    dp = np.asarray(dp_physical, dtype=float)
    return dp + dp**2 / (2.0 * p_out)


def normalize_dp_to_reference_outlet(dp_physical, p_out):
    """Map a measured ΔP at uniform p_out to the P_atm-vented model basis.

    The incompressible loss is preserved while the compressible conversion is
    re-evaluated at ``P_ATM``. Identity when ``p_out == P_ATM``.
    """
    if not config.COMPRESSIBILITY_ENABLED:
        return dp_physical
    q = incompressible_loss(dp_physical, p_out)
    return compressibility_correct(q, p_out=config.P_ATM)


def evaluate_model_claim(func, data_map, n_points, primary_output='ΔP'):
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', RuntimeWarning)
            out = func(**data_map)
        values = np.asarray(out[primary_output], dtype=float)
        return np.isfinite(values)
    except Exception:
        return np.zeros(n_points, dtype=bool)
