"""Dry ΔP corpus: validation, quality, leakage-free kernels and support votes."""
import math
import os
import re
from dataclasses import dataclass, field

import numpy as np
import pandas as pd
import yaml
from sklearn.neighbors import BallTree

import config

_INPUT_NAMES = [p['name'] for p in config.input_params]
_OUTPUT_NAMES = ['ΔP']
# Relative output uncertainty in YAML: fraction of the measured ΔP, expressed
# on the same sigma_format scale as absolute sigma values.
_OUTPUT_REL_NAMES = {'ΔP_rel': 'ΔP'}
_SIGMA_KEYS = set(_INPUT_NAMES) | set(_OUTPUT_NAMES) | set(_OUTPUT_REL_NAMES)
_ESSENTIAL_NAMES = ['ΔP']
_LOG_MASK = np.array([p['logScaling'] for p in config.input_params], dtype=bool)
_SIGMA_LINEAR = config.SIGMA_INPUT_FLOOR_LINEAR_1SIGMA
_SIGMA_LOG = config.SIGMA_INPUT_FLOOR_LOG_1SIGMA
_Y_FLOOR = np.array([config.SIGMA_OUTPUT_FLOOR_1SIGMA['ΔP']])
_E1 = np.array([p['e1'] for p in config.essential_params])
_E2 = np.array([p['e2'] for p in config.essential_params])
_D_MAX = math.sqrt(-2.0 * math.log(config.K_MIN_BALLTREE))
_LENGTH = {'D_p', 'D', 'L'}
_MASS_FLOW = {'G_G_in'}
_ALLOWED_AUX = {'G_G_in', 'G_v_in', 'P_in', 'P_out', 'T_G_in', 'A_cs',
                'velocity_state', 'ρ_G', 'μ_G', 'Notes', 'Admitted'}
_MEASUREMENT_STATE_ALIASES = {'inlet': 'inlet', 'in': 'inlet',
                              'outlet': 'outlet', 'out': 'outlet',
                              'reference': 'outlet'}
# Column names facing the contributor -> internal names. Internal model-input
# names (U_s_G_in, phi_s, T_G_in, ...) stay unchanged.
_COLUMN_ALIASES = {
    **config.INPUT_ALIASES,
    'G_m': 'G_G_in', 'G_G_in': 'G_G_in',
    'G_v': 'G_v_in', 'G_v_in': 'G_v_in',
    'T_G': 'T_G_in', 'T': 'T_G_in', 'T_G_in': 'T_G_in',
    'rho_G': 'ρ_G', 'mu_G': 'μ_G', 'ρ_G': 'ρ_G', 'μ_G': 'μ_G',
    'DP': 'ΔP', 'Delta_P': 'ΔP', 'ΔP': 'ΔP',
    'varepsilon': 'ε', 'phi_s': 'phi_s',
    'ϕ_s': 'phi_s', 'φ_s': 'phi_s',
}
# Columns retained in historical dry CSVs but irrelevant to ΔP. They are
# ignored, not required and never used to derive wet-state corrections.
_LEGACY_IGNORE = {
    'χ_G_in_CO2', 'χ_G_in_H2O', 'χ_G_in_O2', 'χ_G_in_N2',
    'R_L__G', 'T_L_in', 'T_G_out', 'T_L_out', 'G_cond_out',
    'G_G_out', 'G_L_out', 'χ_G_out_CO2', 'χ_G_out_H2O',
    'χ_G_out_O2', 'χ_G_out_N2', 'σ_p',
}

# --- Strict header units ---------------------------------------------------
# SI base/derived dimensions: (length, mass, time, temperature). Conversion
# targets are m, kg, s, Pa, °C, m/s, kg/s, m³/s and m². Every data column must
# carry a recognized unit; there is deliberately no implicit length unit.
_DIM = {
    'dimensionless': (0, 0, 0, 0),
    'length': (1, 0, 0, 0),
    'area': (2, 0, 0, 0),
    'volume': (3, 0, 0, 0),
    'time': (0, 0, 1, 0),
    'temperature': (0, 0, 0, 1),
    'pressure': (-1, 1, -2, 0),
    'velocity': (1, 0, -1, 0),
    'mass_flow': (0, 1, -1, 0),
    'volumetric_flow': (3, 0, -1, 0),
    'density': (-3, 1, 0, 0),
    'viscosity': (-1, 1, -1, 0),
}
_EXPECTED_DIM = {
    'D': 'length', 'L': 'length', 'D_p': 'length',
    'phi_s': 'dimensionless', 'ε': 'dimensionless',
    'ΔP': 'pressure', 'P_in': 'pressure', 'P_out': 'pressure',
    'U_s_G_in': 'velocity', 'G_G_in': 'mass_flow',
    'G_v_in': 'volumetric_flow', 'A_cs': 'area',
    'T_G_in': 'temperature', 'ρ_G': 'density', 'μ_G': 'viscosity',
}
_PREFIX = {
    'Y': 1e24, 'Z': 1e21, 'E': 1e18, 'P': 1e15, 'T': 1e12,
    'G': 1e9, 'M': 1e6, 'k': 1e3, 'h': 1e2, 'da': 1e1,
    'd': 1e-1, 'c': 1e-2, 'm': 1e-3, 'u': 1e-6, 'µ': 1e-6,
    'n': 1e-9, 'p': 1e-12, 'f': 1e-15, 'a': 1e-18,
}
# symbol: (dimension, factor to SI); g is expressed in kg so prefixes work
# naturally (kg -> 1, g -> 1e-3, mg -> 1e-6).
_UNIT_BASE = {
    'm': ('length', 1.0),
    'g': ('mass', 1e-3),
    's': ('time', 1.0),
    'min': ('time', 60.0),
    'h': ('time', 3600.0),
    'Pa': ('pressure', 1.0),
    'Pas': ('viscosity', 1.0),
    'P': ('viscosity', 0.1),
    'bar': ('pressure', 1e5),
    'L': ('volume', 1e-3),
    'l': ('volume', 1e-3),
}
_TEMP_UNITS = {'°C', 'C', '℃', 'K'}
_DIMENSIONLESS_UNITS = {'-', '1'}
# Optional gas-state cells fall back to the YAML global only when genuinely
# empty. A non-empty but unparseable value must not masquerade as missing.
_STRICT_GAS_NUMERIC = {'T_G_in', 'ρ_G', 'μ_G'}


def _unit_power(dim, exponent):
    return tuple(v * exponent for v in dim)


def _multiply_dim(a, b, sign=1):
    return tuple(x + sign*y for x, y in zip(a, b))


def _parse_unit_token(token):
    """Parse one unit factor, e.g. mm, kPa, cm, m3, h.

    Returns (dimension vector, factor to SI). Prefixes may be attached to any
    compatible base symbol; unknown prefixes/units are rejected.
    """
    token = token.strip()
    if token in _TEMP_UNITS or token in _DIMENSIONLESS_UNITS:
        if token in _TEMP_UNITS:
            return _DIM['temperature'], 1.0
        return _DIM['dimensionless'], 1.0
    if not token:
        raise ValueError('empty unit')

    # Normalize m³, m^3, m-3 etc. to base symbol + signed integer exponent.
    token = token.replace('^', '')
    token = token.replace('⁰', '0').replace('¹', '1').replace('²', '2')
    token = token.replace('³', '3').replace('⁴', '4').replace('⁵', '5')
    match = re.fullmatch(r'([A-Za-zµ]+?)([+-]?\d+)', token)
    exponent = 1
    symbol = token
    if match:
        symbol, exp_text = match.groups()
        exponent = int(exp_text)

    candidates = [(symbol, 1.0)]
    for prefix, factor in sorted(_PREFIX.items(), key=lambda kv: -len(kv[0])):
        if symbol.startswith(prefix) and len(symbol) > len(prefix):
            candidates.append((symbol[len(prefix):], factor))
    for base, prefix_factor in candidates:
        if base not in _UNIT_BASE:
            continue
        dim_name, base_factor = _UNIT_BASE[base]
        dim = _DIM.get(dim_name)
        if dim is None:  # mass is not a named expected quantity but is valid
            dim = (0, 1, 0, 0)
        factor = prefix_factor * base_factor
        return (_unit_power(dim, exponent), factor ** exponent)
    raise ValueError(f"unrecognized unit '{token}'")


def _parse_unit(unit, raw_header):
    """Parse a simple or compound unit and return (dimension, factor, offset)."""
    text = str(unit).strip().replace(' ', '')
    if text in _TEMP_UNITS:
        # Loader convention for T_G is °C. K is converted by offset.
        return _DIM['temperature'], 1.0, (-273.15 if text == 'K' else 0.0)
    if text in _DIMENSIONLESS_UNITS:
        return _DIM['dimensionless'], 1.0, 0.0
    if not text:
        raise ValueError(f"column '{raw_header}': empty unit suffix")
    text = text.replace('·', '*').replace('⋅', '*').replace('.', '*')
    if text.count('/') > 1:
        raise ValueError(f"column '{raw_header}': unsupported unit '{unit}'")
    numerator, slash, denominator = text.partition('/')
    if not numerator:
        raise ValueError(f"column '{raw_header}': unsupported unit '{unit}'")
    num_dim = (0, 0, 0, 0)
    factor = 1.0
    for token in numerator.split('*'):
        dim, f = _parse_unit_token(token)
        num_dim = _multiply_dim(num_dim, dim)
        factor *= f
    if slash:
        for token in denominator.split('*'):
            dim, f = _parse_unit_token(token)
            num_dim = _multiply_dim(num_dim, dim, sign=-1)
            factor /= f
    return num_dim, factor, 0.0


def _clean_columns(df):
    """Validate header units, rename public columns and convert to SI.

    There is no fallback unit: a dimensional column without a recognized
    ``Name [unit]`` suffix is an error. This prevents silent mm/m mistakes.
    """
    rename, conversions = {}, {}
    seen = set()
    for col in df.columns:
        raw = str(col).replace('﻿', '').strip()
        name, unit = raw, None
        if '[' in raw or ']' in raw:
            if not (raw.endswith(']') and raw.count('[') == 1 and raw.count(']') == 1):
                raise ValueError(f"malformed column header '{raw}'; expected 'Name [unit]'")
            name, unit = raw[:raw.rfind('[')].strip(), raw[raw.rfind('[') + 1:-1].strip()
        canonical = _COLUMN_ALIASES.get(name, name)
        if canonical in seen:
            raise ValueError(f"duplicate data column after alias resolution: '{name}'")
        seen.add(canonical)
        rename[col] = canonical
        if canonical in _LEGACY_IGNORE or canonical == 'velocity_state':
            continue
        expected = _EXPECTED_DIM.get(canonical)
        if expected is None:
            # Unknown columns are contributor bookkeeping: kept by
            # _clean_columns, dropped by load_corpus. No unit validation.
            continue
        if unit is None:
            raise ValueError(
                f"column '{raw}' lacks a unit suffix; use e.g. '{name} [mm]' "
                f"(SI base unit: {expected})")
        dim, factor, offset = _parse_unit(unit, raw)
        if dim != _DIM[expected]:
            raise ValueError(
                f"column '{raw}' has incompatible unit '{unit}' for '{canonical}'; "
                f"expected {expected}")
        conversions[canonical] = (factor, offset)
    df = df.rename(columns=rename)
    df = df.drop(columns=[c for c in df.columns if c in _LEGACY_IGNORE])
    for name, (factor, offset) in conversions.items():
        if name in df:
            raw = df[name]
            if name in _STRICT_GAS_NUMERIC:
                text = raw.astype('string').str.strip()
                parsed = pd.to_numeric(text, errors='coerce')
                bad = text.notna() & text.ne('') & parsed.isna()
                if bad.any():
                    rows = ', '.join(str(i + 2) for i in raw.index[bad][:5])
                    raise ValueError(
                        f"column '{name}' has non-numeric gas-state values "
                        f"at CSV/data rows {rows}; leave the cell empty to "
                        "inherit gas_state or enter a number")
            df[name] = pd.to_numeric(raw, errors='coerce') * factor + offset
    for c in df.columns:
        if c == 'Admitted':
            # Selection/audit column is textual boolean, never unit-converted.
            continue
        if c not in {'velocity_state'} and c not in conversions:
            df[c] = pd.to_numeric(df[c], errors='coerce')
    return df


def parse_fitted_models(value, facility_id):
    valid = {m['name'] + 'pressure' for m in config.src_models}
    if value is None:
        raise ValueError(f"exp dataset '{facility_id}': fitted_models is required (use [])")
    if not isinstance(value, list):
        raise ValueError(f"exp dataset '{facility_id}': fitted_models must be a list")
    bad = sorted(set(value) - valid)
    if bad:
        raise ValueError(f"exp dataset '{facility_id}': unknown fitted_models {bad}")
    return list(dict.fromkeys(value))


def parse_validated_against(value, facility_id):
    if not isinstance(value, dict) or not value:
        raise ValueError(f"CFD dataset '{facility_id}': validated_against must be a non-empty mapping")
    exp = []
    for target, kind in value.items():
        if kind not in {'exp', 'cfd'}:
            raise ValueError(f"CFD dataset '{facility_id}': target {target} has invalid kind {kind}")
        if kind == 'exp':
            exp.append(str(target))
    if not exp:
        raise ValueError(f"CFD dataset '{facility_id}': no experimental validation target")
    return exp


def leakage_excluded_dataset_mask(datasets, model_ids):
    """Direct fits + same-facility siblings + directly validated CFD proxies."""
    ids = set(model_ids or ())
    direct = np.array([bool(ids & set(d.fitted_models or ())) for d in datasets])
    if not direct.any():
        return np.zeros(len(datasets), dtype=bool)
    barred = {d.facility_id for d, hit in zip(datasets, direct) if hit}
    out = []
    for j, d in enumerate(datasets):
        excluded = bool(direct[j]) or d.facility_id in barred
        if getattr(d, 'data_kind', 'exp') == 'cfd':
            excluded |= bool(barred & set(getattr(d, 'validated_against', None) or ()))
        out.append(excluded)
    return np.asarray(out, dtype=bool)


@dataclass
class ExpDataset:
    dataset_id: str
    facility_id: str
    source: str = ''
    X: pd.DataFrame = None
    Y: pd.DataFrame = None
    sigma: dict = field(default_factory=dict)
    sigma_out: np.ndarray = None       # per-point 1σ absolute ΔP uncertainty
    fitted_models: list = field(default_factory=list)
    data_kind: str = 'exp'
    validated_against: list = None
    synthetic: bool = False
    r2: float = None
    v_balance: float = 1.0       # compatibility name; no wet balance in dry build
    v_complete: float = 1.0      # dataset-level aggregate (median of points)
    v_complete_points: np.ndarray = None
    v_consistency: float = 1.0
    v_plot: float = 1.0
    v_instr: float = 1.0
    v_cfd: float = 1.0
    eps_inlet_flow: float = None
    meta: dict = field(default_factory=dict)

    @property
    def v_synth(self):
        return float(self.r2) if self.synthetic and self.r2 is not None else (
            config.R2_DEFAULT_SYNTH if self.synthetic else 1.0)

    @property
    def v_E(self):
        return float(self.v_balance * self.v_synth * self.v_complete *
                     self.v_consistency * self.v_cfd *
                     self.v_plot * self.v_instr)

    @property
    def quality(self):
        return {'v_balance': self.v_balance, 'v_synth': self.v_synth,
                'v_complete': self.v_complete, 'v_consistency': self.v_consistency,
                'v_cfd': self.v_cfd, 'v_plot': self.v_plot,
                'v_instr': self.v_instr}


def _completeness_points(meta, X):
    """Per-point v_complete from the appendix completeness penalties.

    sphericity not reported (estimated from shape) → 0.2;
    void fraction not reported (estimated from particle shape) →
    max(0.3, 6 D_p/D), point-dependent. Floor 0.1.
    """
    flags = meta.get('completeness_flags') or {}
    pen = 0.2 if flags.get('sphericity_estimated') else 0.0
    base = 1.0 - pen
    if flags.get('void_fraction_estimated'):
        vf_pen = np.maximum(0.3, 6.0 * X['D_p'].to_numpy(float) / X['D'].to_numpy(float))
        return np.maximum(base - vf_pen, 0.1)
    return np.full(len(X), max(base, 0.1))


def _plot_quality(meta):
    if meta.get('source_kind', 'table') != 'plot':
        return 1.0
    flags = meta.get('plot_flags') or {}
    value = 1.0
    if flags.get('low_resolution') or flags.get('low_resolution_blurry'):
        value -= 0.15
    if flags.get('overlapping_symbols'):
        value -= 0.20
    return max(value, 0.1)


def _cfd_quality(meta, facility_id):
    validation = meta.get('cfd_validation') or {}
    err = validation.get('err_pct')
    r2 = validation.get('r2')
    if err is None and r2 is None:
        raise ValueError(f"CFD dataset '{facility_id}': cfd_validation.err_pct or r2 is required")
    if err is not None:
        err = float(err)
        if not math.isfinite(err) or err < 0:
            raise ValueError(f"CFD dataset '{facility_id}': invalid err_pct {err}")
        return max(0.0, (1.0 - math.sqrt(err / 100.0)) ** 2) if err <= 100 else 0.0
    r2 = float(r2)
    if not math.isfinite(r2) or not 0 <= r2 <= 1:
        raise ValueError(f"CFD dataset '{facility_id}': invalid r2 {r2}")
    return r2


def _prepare_points(df, meta, facility_id, return_audit=False):
    # Fully empty rows (spreadsheet noise from hand-copied tables) are skipped
    # entirely and are not counted as dropped points. Keep the original row
    # index so the processor can write an audit column back to the CSV.
    df = df.replace(r'^\s*$', np.nan, regex=True)
    df = df.dropna(how='all')
    all_rows = df.index.copy()
    n0 = len(df)
    defaults = meta.get('input_defaults') or {}
    for key, value in defaults.items():
        if key in _INPUT_NAMES and key in df:
            df[key] = df[key].fillna(value)

    # Global gas state (YAML gas_state) supplies constant rig conditions for
    # facilities that report one operating point; per-row CSV columns take
    # precedence. P_out is the outlet pressure, uniform across a series; inlet
    # pressure varies per row as P_in = P_out + ΔP.
    gas_state = _parse_gas_state(meta, facility_id)
    if 'P_out' in gas_state:
        if 'P_out' not in df:
            df['P_out'] = gas_state['P_out']
        else:
            df['P_out'] = df['P_out'].fillna(gas_state['P_out'])
    if 'T_G_in' in gas_state:
        if 'T_G_in' not in df:
            df['T_G_in'] = gas_state['T_G_in']
        else:
            df['T_G_in'] = df['T_G_in'].fillna(gas_state['T_G_in'])
    # rho_G/mu_G are rig-level defaults for missing per-row cells. Per-row
    # values override the YAML global, including a bad global value: admission
    # is decided on the resolved combination for each row.
    for key, column in (('rho_G', 'ρ_G'), ('mu_G', 'μ_G')):
        if key not in gas_state:
            continue
        if column not in df:
            df[column] = gas_state[key]
        else:
            df[column] = df[column].fillna(gas_state[key])

    T_ref_C = config.T_REF - 273.15
    P_atm = config.P_ATM
    area = df['A_cs'] if 'A_cs' in df else pd.Series(np.nan, index=df.index)
    area = pd.to_numeric(area, errors='coerce').replace(0, np.nan)
    P_out_s = (pd.to_numeric(df['P_out'], errors='coerce') if 'P_out' in df
               else pd.Series(P_atm, index=df.index))
    dp = pd.to_numeric(df['ΔP'], errors='coerce') if 'ΔP' in df else pd.Series(
        np.nan, index=df.index)

    # Resolved gas state is row value -> YAML global -> reference default.
    # T has a hard reference-temperature band; rho/mu are admission-only and
    # keep their ±5% air-equivalence bands. A bad global value can be rescued
    # by an explicit per-row override. Rows failing any band are excluded,
    # not treated as a dataset-wide error.
    T_C = pd.to_numeric(
        df.get('T_G_in', pd.Series(T_ref_C, index=df.index)),
        errors='coerce').fillna(T_ref_C)
    rho_C = (pd.to_numeric(df['ρ_G'], errors='coerce') if 'ρ_G' in df
             else pd.Series(config.RHO_REF, index=df.index)).fillna(config.RHO_REF)
    mu_C = (pd.to_numeric(df['μ_G'], errors='coerce') if 'μ_G' in df
            else pd.Series(config.MU_REF, index=df.index)).fillna(config.MU_REF)
    t_bad = (T_C - T_ref_C).abs() > config.T_REF_ADMISSION_TOL
    rho_bad = (rho_C / config.RHO_REF - 1.0).abs() > config.AIR_EQUIVALENCE_TOL
    mu_bad = (mu_C / config.MU_REF - 1.0).abs() > config.AIR_EQUIVALENCE_TOL
    if 'Admitted' in df:
        explicit = df['Admitted'].astype(str).str.strip().str.lower()
        # Blank means "not manually decided yet" (the processor writes
        # true/false only after a successful dry run); explicit true never
        # overrides an objective band or completeness failure.
        manual_false = explicit.isin({'false', '0', 'no', 'n'})
        manual_unknown = ~explicit.isin(
            {'true', '1', 'yes', 'y', 'false', '0', 'no', 'n', '', 'nan'})
        if manual_unknown.any():
            bad_rows = ', '.join(str(i) for i in df.index[manual_unknown][:5])
            raise ValueError(
                f"dataset '{facility_id}': Admitted must be true/false "
                f"(unrecognised values at row indices {bad_rows})")
    else:
        manual_false = pd.Series(False, index=df.index)

    excluded_reason = pd.Series('', index=df.index, dtype=object)
    for bad, label in ((t_bad, 'T outside reference band'),
                       (rho_bad, 'rho_G outside air-equivalence band'),
                       (mu_bad, 'mu_G outside air-equivalence band'),
                       (manual_false, 'excluded by Admitted=false')):
        excluded_reason.loc[bad] = excluded_reason.loc[bad] + label + '; '
    df = df.loc[excluded_reason == ''].copy()

    required = _INPUT_NAMES
    missing = [c for c in required if c not in df]
    if missing:
        raise ValueError(f"dataset '{facility_id}': missing input columns {missing}")
    if 'ΔP' not in df:
        raise ValueError(f"dataset '{facility_id}': missing ΔP output")
    if len(df) == 0:
        audit = {idx: (False, str(excluded_reason.loc[idx])) for idx in all_rows}
        if return_audit:
            return None, None, None, n0, audit
        raise ValueError(f"dataset '{facility_id}': no rows passed gas admission")

    # Drop incomplete rows before validating series-level pressure uniformity
    # so one bad row cannot invalidate otherwise complete measurements.
    keep_complete = df[required + ['ΔP']].notna().all(axis=1)
    incomplete_idx = df.index[~keep_complete]
    excluded_reason.loc[incomplete_idx] = (
        excluded_reason.loc[incomplete_idx] + 'incomplete required input/ΔP; ')
    df = df.loc[keep_complete].copy()
    if len(df) == 0:
        audit = {idx: (False, str(excluded_reason.loc[idx])) for idx in all_rows}
        if return_audit:
            return None, None, None, n0, audit
        raise ValueError(f"dataset '{facility_id}': no complete admissible ΔP rows")

    p_out_rows = P_out_s.loc[df.index]
    pout_bad = ~np.isfinite(p_out_rows.to_numpy(float)) | (p_out_rows <= 0)
    if pout_bad.any():
        bad_idx = df.index[pout_bad.to_numpy()]
        excluded_reason.loc[bad_idx] = (
            excluded_reason.loc[bad_idx] + 'P_out missing or non-positive; ')
        df = df.loc[~pout_bad.to_numpy()].copy()
        if len(df) == 0:
            audit = {idx: (False, str(excluded_reason.loc[idx])) for idx in all_rows}
            if return_audit:
                return None, None, None, n0, audit
            raise ValueError(f"dataset '{facility_id}': no rows with a valid P_out")
    # Uniform outlet pressure is required among surviving points; rejected
    # rows cannot invalidate the pressure basis of the retained series.
    if not np.allclose(P_out_s.loc[df.index].to_numpy(float),
                       P_out_s.loc[df.index].iloc[0],
                       rtol=1e-6, atol=1.0):
        raise ValueError(
            f"dataset '{facility_id}': P_out must be uniform across admitted points; "
            "split varying outlet pressures into separate datasets")
    p_out = float(P_out_s.loc[df.index].iloc[0])
    T_K = T_C.loc[df.index] + 273.15

    state_raw = str(meta.get('velocity_state', 'outlet')).strip().lower()
    state = _MEASUREMENT_STATE_ALIASES.get(state_raw)
    if state is None:
        raise ValueError(
            f"dataset '{facility_id}': unknown velocity_state '{state_raw}'; "
            "expected 'inlet' or 'outlet'")
    if state == 'inlet' and 'T_G_in' not in df:
        raise ValueError(
            f"dataset '{facility_id}': velocity_state 'inlet' requires T_G "
            f"(column or gas_state in YAML); refusing silent reference assumption")
    dp = pd.to_numeric(df['ΔP'], errors='coerce') if 'ΔP' in df else pd.Series(
        np.nan, index=df.index)
    p_in = (df['P_in'].fillna(P_out_s + dp) if 'P_in' in df
            else P_out_s + dp)
    # U_s is reduced at its actual measurement plane; inlet volumetric flow
    # G_v is always an inlet quantity and therefore always uses P_in.
    p_velocity = p_in if state == 'inlet' else P_out_s

    # Independent velocity representations. Reported U_s and volumetric flow
    # are local measurements and receive exactly one P/T reduction; mass flow
    # is converted directly to reference density and must not be reduced.
    if 'U_s_G_in' not in df:
        df['U_s_G_in'] = np.nan
    u_reported = pd.to_numeric(df['U_s_G_in'], errors='coerce')
    u_reported_ref = u_reported * (p_velocity / P_atm) * (config.T_REF / T_K)
    df['U_s_G_in'] = u_reported_ref
    if 'G_G_in' in df:
        gm = pd.to_numeric(df['G_G_in'], errors='coerce')
        u_mass = gm / (config.RHO_REF * area.replace(0, np.nan))
        df['U_s_G_in'] = df['U_s_G_in'].fillna(u_mass)
    if 'G_v_in' in df:
        gv = pd.to_numeric(df['G_v_in'], errors='coerce')
        u_vol = (gv / area.replace(0, np.nan) * (p_in / P_atm) *
                 (config.T_REF / T_K))
        df['U_s_G_in'] = df['U_s_G_in'].fillna(u_vol)

    eps_flow = None
    if 'G_G_in' in df and u_reported_ref.notna().any():
        gm = pd.to_numeric(df['G_G_in'], errors='coerce')
        u_mass = gm / (config.RHO_REF * area.replace(0, np.nan))
        both = u_reported_ref.notna() & u_mass.notna() & (u_reported_ref > 0)
        if both.any():
            eps = np.abs(u_reported_ref[both] - u_mass[both]) / np.maximum(
                np.abs(u_reported_ref[both]), 1e-12)
            eps_flow = float(eps.median()) if len(eps) else None

    audit = {idx: (str(excluded_reason.loc[idx]) == '',
                    str(excluded_reason.loc[idx])) for idx in all_rows}
    X = df[_INPUT_NAMES].astype(float).copy()
    Y = df[['ΔP']].astype(float).copy()
    # Preserve the unnormalized output for relative measurement uncertainties.
    Y.attrs['dp_raw'] = df['ΔP'].to_numpy(float).copy()
    Y.attrs['p_out'] = p_out
    if not math.isclose(p_out, P_atm, rel_tol=0.0, abs_tol=1.0):
        from .design_space_utils import normalize_dp_to_reference_outlet
        Y['ΔP'] = normalize_dp_to_reference_outlet(Y['ΔP'].to_numpy(), p_out)
    return X, Y, eps_flow, n0 - len(df), audit


def _parse_gas_state(meta, facility_id):
    """Global per-dataset gas defaults; row-wise bands enforced later.

    P_out is the vent/outlet pressure (constant throughout retained series;
    inlet pressure varies per row as P_in = P_out + ΔP). Global rho_G/mu_G may
    be outside the admission band because complete per-row columns can
    override them; rejecting the global value here would prevent that rescue.
    """
    raw = meta.get('gas_state')
    if raw in (None, {}):
        return {}
    if not isinstance(raw, dict):
        raise ValueError(f"dataset '{facility_id}': gas_state must be a mapping")
    out = {}
    for key in ('P_out', 'T_G', 'T_G_in', 'rho_G', 'mu_G'):
        if raw.get(key) is not None:
            value = float(raw[key])
            canonical = 'T_G_in' if key in {'T_G', 'T_G_in'} else key
            if not math.isfinite(value):
                raise ValueError(f"dataset '{facility_id}': gas_state.{key} must be finite")
            if canonical == 'T_G_in':
                if value <= -273.15:
                    raise ValueError(
                        f"dataset '{facility_id}': gas_state.{key} is below absolute zero")
            elif value <= 0:
                raise ValueError(f"dataset '{facility_id}': gas_state.{key} must be positive")
            out[canonical] = value
    return out


def _parse_sigma(meta):
    raw = meta.get('sigma') or {}
    fmt = str(meta.get('sigma_format', '1sigma')).lower()
    divisor = 2.0 if fmt.startswith('2') else 1.0
    out = {}
    for key, value in raw.items():
        if key not in _SIGMA_KEYS:
            continue
        value = float(value) / divisor
        if not np.isfinite(value) or value < 0:
            raise ValueError(f"sigma.{key} must be finite and non-negative")
        if key in _LENGTH:
            # Corpus YAML convention: lengths are declared in mm.
            value *= 1e-3
        out[key] = value
    return out


def _output_sigma_points(sigma, dp_measured, p_out):
    """Per-point 1σ ΔP uncertainty on the P_atm-normalized model basis.

    Absolute and relative components, when both declared, are independent
    and combined in quadrature. Relative uncertainty refers to the raw
    measured reading; the compressibility derivative maps it to the same
    basis as Y. No global reproducibility floor is added here: gating is
    active only when the contributor declared output accuracy.
    """
    dp = np.asarray(dp_measured, float)
    sig_abs = float(sigma.get('ΔP', 0.0))
    sig_rel = float(sigma.get('ΔP_rel', 0.0))
    sig_raw = np.sqrt(sig_abs**2 + (sig_rel * np.abs(dp))**2)
    if not config.COMPRESSIBILITY_ENABLED or math.isclose(
            p_out, config.P_ATM, rel_tol=0.0, abs_tol=1.0):
        return sig_raw
    from .design_space_utils import incompressible_loss
    q = incompressible_loss(dp, p_out)
    # d[normalize_dp_to_reference_outlet]/d[dp_measured]
    dq_dp = 1.0 + dp / p_out
    df_dq = 1.0 / np.sqrt(1.0 + 2.0 * q / config.P_ATM)
    return sig_raw * dq_dp * df_dq


def load_corpus(data_dir=config.EXP_DATA_DIR):
    if not os.path.isabs(data_dir):
        data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                data_dir)
    datasets = []
    if not os.path.isdir(data_dir):
        return datasets
    for fname in sorted(os.listdir(data_dir)):
        if fname.startswith('_') or not fname.endswith('.yaml'):
            continue
        stem = fname[:-5]
        path = os.path.join(data_dir, fname)
        with open(path, encoding='utf-8') as f:
            meta = yaml.safe_load(f) or {}
        csv_path = os.path.join(data_dir, stem + '.csv')
        if not os.path.exists(csv_path):
            raise ValueError(f'metadata {fname} has no matching {stem}.csv')
        facility = str(meta.get('facility_id') or stem)
        fitted = parse_fitted_models(meta.get('fitted_models'), facility)
        kind = meta.get('data_kind', 'exp')
        validated = None
        if kind == 'cfd':
            validated = parse_validated_against(meta.get('validated_against'), facility)
        df = _clean_columns(pd.read_csv(csv_path, comment='#'))
        # Extra columns are contributor bookkeeping (or anything else) and
        # are simply ignored; only the required inputs and ΔP are consumed.
        df = df.drop(columns=[c for c in df.columns
                              if c not in _INPUT_NAMES
                              and c not in _OUTPUT_NAMES
                              and c not in _ALLOWED_AUX])
        X, Y, eps_flow, dropped, _audit = _prepare_points(df, meta, facility)
        sigma = _parse_sigma(meta)
        v_cons = 1.0
        if eps_flow is not None:
            v_cons *= math.exp(-(eps_flow / config.SIGMA_CONSISTENCY_INLET_FLOW) ** 2)
        v_complete_pts = _completeness_points(meta, X)
        dp_raw = Y.attrs.get('dp_raw', Y['ΔP'].to_numpy(float))
        p_out = float(Y.attrs.get('p_out', config.P_ATM))
        sigma_out = (_output_sigma_points(sigma, dp_raw, p_out)
                     if ('ΔP' in sigma or 'ΔP_rel' in sigma) else None)
        v_instr_tier = float(meta.get('v_instr', 1.0))
        if 'ΔP' in sigma:
            # Appendix tier refinement for an absolute accuracy spec. A
            # relative spec has no unique absolute value to compare with the
            # fixed Pa reproducibility floor; it acts through the vote gate.
            repro_dp = float(config.SIGMA_OUTPUT_FLOOR_1SIGMA['ΔP'])
            sigma_dp = sigma['ΔP']
            ratio = repro_dp / sigma_dp if sigma_dp > 0 else math.inf
            v_instr = max(0.5, min(ratio, v_instr_tier))
        else:
            v_instr = v_instr_tier
        ds = ExpDataset(
            dataset_id=stem, facility_id=facility, source=str(meta.get('source', '')),
            X=X, Y=Y, sigma=sigma, sigma_out=sigma_out, fitted_models=fitted, data_kind=kind,
            validated_against=validated, synthetic=bool(meta.get('synthetic', False)),
            r2=meta.get('r2'), v_complete_points=v_complete_pts,
            v_complete=float(np.median(v_complete_pts)) if len(v_complete_pts) else 1.0,
            v_consistency=v_cons, v_plot=_plot_quality(meta),
            v_instr=v_instr,
            v_cfd=_cfd_quality(meta, facility) if kind == 'cfd' else 1.0,
            eps_inlet_flow=eps_flow, meta=meta)
        ds.n_dropped = dropped
        datasets.append(ds)

    return datasets


class ExpDataLayer:
    def __init__(self, datasets):
        self.datasets = list(datasets)
        self._cache_key = None
        self._cache_candidates = None
        self._v_density = None
        if not datasets:
            self.X = np.empty((0, len(_INPUT_NAMES)))
            self.Y = np.empty((0, 1))
            self.measured = np.empty((0, 1), bool)
            self.facility_idx = np.array([], int)
            self.ds_idx = np.array([], int)
            self.facility_ids = []
            self.support_weights = np.array([])
            self._v_E = np.array([])
            self._group_caps = np.array([])
            return

        Xs, Ys, measured, sigmas, ds_idx, fac_idx = [], [], [], [], [], []
        facility_ids = list(dict.fromkeys(d.facility_id for d in datasets))
        self.facility_ids = facility_ids
        fmap = {f: i for i, f in enumerate(facility_ids)}
        self.ds_facility = np.array([fmap[d.facility_id] for d in datasets])
        self._v_E = np.array([d.v_E for d in datasets])
        self.support_weights = self.vote_weights()
        for j, d in enumerate(datasets):
            n = len(d.X)
            Xs.append(d.X.to_numpy(float))
            Ys.append(d.Y.to_numpy(float))
            measured.append(np.isfinite(d.Y.to_numpy(float)))
            ds_idx.append(np.full(n, j))
            # CFD with one present experimental target shares that rig's
            # facility for residual splitting; otherwise keep its own node.
            eff = fmap[d.facility_id]
            if d.data_kind == 'cfd' and len(d.validated_against or []) == 1:
                target = d.validated_against[0]
                if target in fmap:
                    eff = fmap[target]
            fac_idx.append(np.full(n, eff))
        self.X = np.vstack(Xs)
        self.Y = np.vstack(Ys)
        self.measured = np.vstack(measured)
        self.ds_idx = np.concatenate(ds_idx)
        self.facility_idx = np.concatenate(fac_idx)
        self.v_quality_partial = np.concatenate([
            np.full(len(d.X), d.v_E / d.v_complete) * d.v_complete_points
            for d in datasets])
        self._v_plot = np.concatenate([np.full(len(d.X), d.v_plot) for d in datasets])
        self.v_instr = np.concatenate([np.full(len(d.X), d.v_instr) for d in datasets])
        self.sigma_out = np.concatenate([
            d.sigma_out if d.sigma_out is not None else np.full(len(d.X), np.nan)
            for d in datasets])

        # Declared sensor ellipsoids only; reproducibility floors enter
        # separately so they are not counted twice.
        sig = np.zeros_like(self.X)
        for e, ds_j in enumerate(self.ds_idx):
            d = datasets[ds_j]
            for j, name in enumerate(_INPUT_NAMES):
                sig[e, j] = float(d.sigma.get(name, 0.0))
        self.sigma_eff = sig / self._v_plot[:, None]
        repro = np.zeros_like(self.X)
        for j, name in enumerate(_INPUT_NAMES):
            repro[:, j] = (np.maximum(0.01*self.X[:, j], _SIGMA_LOG[name])
                           if _LOG_MASK[j] else _SIGMA_LINEAR[name])
        self.sigma_repro = repro
        xsafe = np.maximum(self.X, 1e-12)
        self.sigma_eff_rel = np.where(_LOG_MASK[None, :], self.sigma_eff/xsafe,
                                      self.sigma_eff)
        self.sigma_repro_rel = np.where(_LOG_MASK[None, :], repro/xsafe, repro)
        eff_scale = np.where(_LOG_MASK[None, :], self.sigma_eff_rel, self.sigma_eff)
        repro_scale = np.where(_LOG_MASK[None, :], self.sigma_repro_rel, repro)
        scale = np.sqrt(2*np.max(eff_scale**2, axis=0) +
                        np.max(repro_scale**2, axis=0))
        self._tree_scale = np.maximum(scale, 1e-12)
        q = np.where(_LOG_MASK[None, :], np.log(np.maximum(self.X, 1e-12)), self.X)
        self._tree = BallTree(q / self._tree_scale[None, :],
                              leaf_size=min(40, max(1, len(q))))
        self._build_components()
        self._source_components = np.asarray(
            [self._node_component[('cfd:' if d.data_kind == 'cfd' else 'exp:') + d.facility_id]
             for d in datasets], int)
        self._facility_components = np.asarray([
            self._node_component['exp:'+fid] if 'exp:'+fid in self._node_component
            else self._node_component['cfd:'+fid] for fid in facility_ids], int)

    def _build_components(self):
        """Union dataset sources and validation targets; count physical rigs."""
        parent = {}

        def find(x):
            parent.setdefault(x, x)
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        for d in self.datasets:
            kind = 'cfd' if d.data_kind == 'cfd' else 'exp'
            node = ('cfd:' if kind == 'cfd' else 'exp:') + d.facility_id
            find(node)
            for target in (d.validated_against or []):
                tn = 'exp:' + target
                union(node, tn)
        groups = {}
        for node in list(parent):
            root = find(node)
            groups.setdefault(root, []).append(node)
        self._component_of_ds = []
        caps = []
        roots = list(groups)
        root_to_g = {r: i for i, r in enumerate(roots)}
        for d in self.datasets:
            node = ('cfd:' if d.data_kind == 'cfd' else 'exp:') + d.facility_id
            self._component_of_ds.append(root_to_g[find(node)])
        for root in roots:
            # Distinct experimental rig names, including phantom validation rigs.
            caps.append(len({n for n in groups[root] if n.startswith('exp:')}))
        self._component_of_ds = np.array(self._component_of_ds, int)
        self._node_component = {node: root_to_g[find(node)] for node in parent}
        self._group_caps = np.array(caps, float)
        self._n_components = len(roots)

    def vote_weights(self, datasets_mask=None):
        if datasets_mask is None:
            return self.support_weights.copy() if hasattr(self, 'support_weights') and len(self.support_weights) else self._vote_weights_all()
        mask = np.asarray(datasets_mask, bool)
        v = self._v_E[mask]
        vmax = float(np.max(v, initial=0.0))
        k = (config.SUPPORT_K_MAX_INFLATE if vmax <= 0 else
             min(1.0 / vmax, config.SUPPORT_K_MAX_INFLATE))
        if config.SUPPORT_K_OVERRIDE is not None:
            k = float(config.SUPPORT_K_OVERRIDE)
        full = np.zeros(len(self.datasets))
        full[mask] = np.minimum(1.0, k*v)
        return full

    def _vote_weights_all(self):
        v = self._v_E
        vmax = float(np.max(v, initial=0.0))
        k = (config.SUPPORT_K_MAX_INFLATE if vmax <= 0 else
             min(1.0 / vmax, config.SUPPORT_K_MAX_INFLATE))
        if config.SUPPORT_K_OVERRIDE is not None:
            k = float(config.SUPPORT_K_OVERRIDE)
        return np.minimum(1.0, k*v)

    def point_validity(self):
        if not self.datasets:
            return np.array([])
        return self.v_quality_partial * self.density_weights()

    def density_weights(self):
        if not self.datasets:
            return np.array([])
        if self._v_density is not None:
            return self._v_density
        E = len(self.X)
        nf = len(self.facility_ids)
        sums = np.zeros((E, nf))
        q = self._query_matrix(self.X)
        for e in range(E):
            idx = self._tree.query_radius(q[e:e+1], r=_D_MAX)[0]
            idx = idx[idx != e]
            if not len(idx):
                continue
            K = np.exp(-0.5 * self._d2(e, idx))
            keep = K >= config.K_MIN_STRICT
            idx, K = idx[keep], K[keep]
            np.add.at(sums[e], self.facility_idx[idx], K)
        own = self.facility_idx
        sums[np.arange(E), own] = 0.0
        n_indep = np.minimum(sums, 1.0).sum(axis=1)
        self._v_density = np.minimum(np.log(n_indep + 2.0) / math.log(4.0), 1.0)
        return self._v_density

    def _query_matrix(self, X):
        X = np.asarray(X, float)
        q = np.where(_LOG_MASK[None, :], np.log(np.maximum(X, 1e-12)), X)
        return q / self._tree_scale[None, :]

    def _d2(self, e, idx):
        """Experimental-point density distance: both ellipsoids + repro."""
        xe, xs = self.X[e], self.X[idx]
        den = (self.sigma_eff[e][None, :]**2 + self.sigma_eff[idx]**2
               + self.sigma_repro[idx]**2)
        den_rel = (self.sigma_eff_rel[e][None, :]**2 + self.sigma_eff_rel[idx]**2
                   + self.sigma_repro_rel[idx]**2)
        lin = (xe[None, :]-xs)**2/np.maximum(den, 1e-30)
        dlog = (np.log(np.maximum(xe, 1e-12))[None, :] -
                np.log(np.maximum(xs, 1e-12)))**2/np.maximum(den_rel, 1e-30)
        return np.where(_LOG_MASK[None, :], dlog, lin).sum(axis=1)

    def _d2_design(self, x, idx):
        """Design-point support: supporter ellipsoid + repro at supporter."""
        xs = self.X[idx]
        den = self.sigma_eff[idx]**2 + self.sigma_repro[idx]**2
        den_rel = self.sigma_eff_rel[idx]**2 + self.sigma_repro_rel[idx]**2
        lin = (x[None, :]-xs)**2/np.maximum(den, 1e-30)
        dlog = (np.log(np.maximum(x, 1e-12))[None, :] -
                np.log(np.maximum(xs, 1e-12)))**2/np.maximum(den_rel, 1e-30)
        return np.where(_LOG_MASK[None, :], dlog, lin).sum(axis=1)

    def _candidates(self, X):
        X = np.asarray(X, float)
        key = (X.shape, hash(X.tobytes()))
        if key == self._cache_key:
            return self._cache_candidates
        q = self._query_matrix(X)
        out = []
        for i in range(len(X)):
            idx = self._tree.query_radius(q[i:i+1], r=_D_MAX)[0]
            if len(idx):
                K = np.exp(-0.5 * self._d2_design(X[i], idx))
                keep = K >= config.K_MIN_STRICT
                idx, K = idx[keep], K[keep]
            else:
                K = np.array([])
            out.append((idx, K))
        self._cache_key, self._cache_candidates = key, out
        return out

    def leakage_mask(self, model_ids):
        mask = leakage_excluded_dataset_mask(self.datasets, model_ids)
        return mask[self.ds_idx] if len(self.ds_idx) else np.array([], bool)

    def support_outputs(self, X, Y_pred, excluded_models=(), datasets_mask=None):
        Y_pred = np.asarray(Y_pred, float)
        if Y_pred.ndim == 1:
            Y_pred = Y_pred[:, None]
        excluded = leakage_excluded_dataset_mask(self.datasets, excluded_models)
        active = ~excluded
        if datasets_mask is not None:
            active &= np.asarray(datasets_mask, bool)
        if not self.datasets:
            return np.ones((len(X), 1)), [([], [])]
        weights = self.vote_weights(active) if datasets_mask is not None else self.support_weights
        if excluded.any():
            weights = weights.copy()
            weights[excluded] = 0.0
        v = np.ones((len(X), 1))
        dev = [([], [])]
        cands = self._candidates(X)
        for i, (idx, K) in enumerate(cands):
            if not len(idx) or not np.isfinite(Y_pred[i, 0]):
                continue
            ds = self.ds_idx[idx]
            ok = active[ds] & self.measured[idx, 0]
            if not ok.any():
                continue
            idx, K, ds = idx[ok], K[ok], ds[ok]
            delta = np.abs(Y_pred[i, 0] - self.Y[idx, 0]) / np.maximum(
                np.abs(self.Y[idx, 0]), _Y_FLOOR[0])
            # Within declared output measurement noise: no corroboration and
            # no contradiction. Undeclared output sigma (NaN) keeps voting.
            sig_out = self.sigma_out[idx]
            noisy = np.isfinite(sig_out) & (
                np.abs(Y_pred[i, 0] - self.Y[idx, 0])
                <= config.V_EXP_NOISE_Z * sig_out)
            delta = delta[~noisy]
            if not len(delta):
                continue
            idx, K, ds = idx[~noisy], K[~noisy], ds[~noisy]
            g = np.clip((_E2[0] - delta) / (_E2[0] - _E1[0]), 0, 1)
            agree = g >= config.V_EXP_SPLIT
            w = K * weights[ds]
            a = np.zeros(len(self.datasets))
            d = np.zeros(len(self.datasets))
            np.add.at(a, ds, np.where(agree, w*g, 0))
            np.add.at(d, ds, np.where(~agree, w*(1-g), 0))
            # One vote per physical source. Multiple dataset files from the
            # same facility coalesce before the source cap, not after it.
            source_a = np.zeros(len(self.facility_ids))
            source_d = np.zeros(len(self.facility_ids))
            np.add.at(source_a, self.ds_facility, a)
            np.add.at(source_d, self.ds_facility, d)
            src_a = np.minimum(source_a, 1.0)
            src_d = np.minimum(source_d, 1.0)
            ga = np.zeros(self._n_components)
            gd = np.zeros(self._n_components)
            np.add.at(ga, self._facility_components, src_a)
            np.add.at(gd, self._facility_components, src_d)
            nplus = np.minimum(ga, self._group_caps).sum()
            nminus = np.minimum(gd, self._group_caps).sum()
            v[i, 0] = np.clip(1 + 0.2*(nplus**2 - nminus**2), 0.1, 2.0)
            dev[0][0].append(delta)
            dev[0][1].append(K)
        return v, dev

    def report_rows(self):
        rows = []
        for j, d in enumerate(self.datasets):
            rows.append({'facility_id': d.facility_id, 'dataset_id': d.dataset_id,
                         'data_kind': d.data_kind, 'n_points': len(d.X),
                         **d.quality, 'v_E': d.v_E,
                         'support_weight': float(self.support_weights[j])
                         if len(self.support_weights) else 0.0})
        return rows


def run(all_outputs, report=None):
    datasets = load_corpus()
    layer = ExpDataLayer(datasets)
    all_outputs = dict(all_outputs)
    all_outputs['exp_layer'] = layer
    all_outputs['exp_datasets'] = datasets
    if report is not None:
        report.writeln('### 2.8 Experimental Data Corpus\n')
        if not datasets:
            report.writeln('No admissible datasets; experimental support is neutral.\n')
            return all_outputs
        report.writeln(f'Loaded **{len(datasets)}** datasets / **{len(layer.X)}** points; '
                       f'global vote scale $\\kappa$ computed from admissible training evidence. '
                       'Only $\\Delta P$ is required; wet composition/flow balances are absent.\n')
        report.writeln('| Facility | Dataset | Kind | N | v_complete | v_consistency | v_plot | v_instr | v_cfd | v_E | w_E |')
        report.writeln('|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|')
        from .cross_validation import year_from_name
        for r in sorted(layer.report_rows(),
                        key=lambda r: (year_from_name(r['dataset_id']),
                                       r['dataset_id'])):
            report.writeln(f"| {r['facility_id']} | {r['dataset_id']} | {r['data_kind']} | "
                           f"{r['n_points']} | {r['v_complete']:.2f} | "
                           f"{r['v_consistency']:.2f} | {r['v_plot']:.2f} | "
                           f"{r['v_instr']:.2f} | {r['v_cfd']:.2f} | "
                           f"{r['v_E']:.3f} | {r['support_weight']:.3f} |")
        report.writeln('')
    return all_outputs
