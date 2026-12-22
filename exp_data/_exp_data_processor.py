"""Interactive dataset-metadata generator for the dry ΔP corpus.

Validates a measurement CSV (strict header units), runs the interview and
writes exp_data/<dataset_id>.yaml next to the CSV (the file stem is the
dataset_id; the dialog sets the physical facility_id). Global gas state
(P_out, T_G, rho_G, mu_G) is stored in YAML `gas_state`, not as extra CSV
columns; P_out must be uniform across the series and P_in = P_out + ΔP is
derived per row when the velocity was measured at the inlet.

Usage (works from the repo root AND from inside exp_data/):
    python exp_data/_exp_data_processor.py
    python _exp_data_processor.py
    python exp_data/_exp_data_processor.py --report [out_dir]
        (non-interactive: load the corpus and write the import report only)

Dialog:
    Q1     CSV file — candidate number or file name      → dataset_id := stem
    [auto] header/unit validation (strict; unknown or missing
           units abort)
    Q1.5b  facility ID (experimental setup or software configuration; might
           be shared) — blank = dataset_id
    Q2     velocity measurement plane [outlet/inlet] — inlet requires T_G
    Q3     global gas state P_out / T_G / rho_G / mu_G (asked only when the
           CSV column is absent or has blank cells; blank = 101325 Pa /
           25 °C / standard air; out-of-band globals only warn because
           per-row overrides may rescue individual rows)
    Q4     source citation
    Q5     fitted source models (leakage declaration; [] = none)
    Q6     source kind [table/plot]      Q6.1/Q6.2 plot quality (plot only)
    Q7     instrumentation quality v_instr
    Q8     completeness flags — sphericity / void fraction estimated from
           shape (per-point v_complete; median shown)
    Q9     measurement accuracies σ per parameter incl. ΔP (Q9.1..Q9.7;
           blank = floor; ΔP refines v_instr at load)
    Q10    review rendered YAML → [Y] write CSV Admitted column + YAML /
           [n] abort / [e] re-edit answers
"""
import argparse
import csv
import os
import sys
from datetime import date

import numpy as np
import pandas as pd

# This module lives inside exp_data/ — put the repo root on sys.path so
# `config` and `src.*` resolve no matter where the script is launched from.
_REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

import config
from src.experimental_data import (
    ExpDataLayer, _clean_columns, _INPUT_NAMES, _parse_sigma,
    _prepare_points, load_corpus, parse_fitted_models,
)

_CORPUS = config.EXP_DATA_DIR
if not os.path.isabs(_CORPUS):
    _CORPUS = os.path.join(_REPO_ROOT, _CORPUS)

_REF_T_C = config.T_REF - 273.15

# Fixed penalties (baked into the generated YAML; the provenance flags are
# stored alongside so they can be re-derived if these ever change)
PEN_PLOT_LOW_RESOLUTION = 0.15
PEN_PLOT_OVERLAPPING_SYMBOLS = 0.20
PEN_SPHERICITY_NOT_REPORTED = 0.2
PEN_VF_FLOOR = 0.3            # void-fraction penalty floor: max(0.3, 6 D_p/D)
V_COMPLETE_FLOOR = 0.1
V_PLOT_FLOOR = 0.1

# Q9 hints: YAML sigma convention — lengths entered in mm (converted by the
# loader), everything else in the loader's SI units.
_SIGMA_HINTS = {
    'D_p': 'mm', 'D': 'mm', 'L': 'mm', 'U_s_G_in': 'm/s',
    'phi_s': '-', 'ε': '-', 'ΔP': 'Pa (absolute; refines v_instr and vote noise band)',
    'ΔP_rel': 'fraction of reading (relative; per-point vote noise band)',
}

_ANSI_BOLD = '\033[1m'
_ANSI_GREEN = '\033[92m'
_ANSI_DGREEN = '\033[32m'
_ANSI_BLUE = '\033[94m'
_ANSI_RED = '\033[91m'
_ANSI_RESET = '\033[0m'


def ask(prompt):
    try:
        return input(prompt).strip()
    except EOFError:
        sys.exit('\nAborted.')


def yes_no(question, default=False):
    suffix = '[Y/n]' if default else '[y/N]'
    while True:
        a = ask(f'{question} {suffix} ').lower()
        if a == '':
            return default
        if a in ('y', 'yes'):
            return True
        if a in ('n', 'no'):
            return False
        print('  please answer y or n')


def ask_number(question, default=None, cast=float, check=None):
    suffix = f' [{default:g}]' if default is not None else ''
    while True:
        a = ask(f'{question}{suffix}: ')
        if a == '' and default is not None:
            value = cast(str(default))
        else:
            try:
                value = cast(a)
            except ValueError:
                print('  enter a number')
                continue
        if check is not None:
            try:
                check(value)
            except ValueError as exc:
                print(f'  {exc}')
                continue
        return value


def _positive(value):
    if not value > 0:
        raise ValueError('must be positive')


def _temperature_c(value):
    if value <= -273.15:
        raise ValueError('temperature must be above -273.15 °C')


def ask_gas_property(question, anchor):
    """Ask for a global gas property; blank/'air' means reference default.

    Values outside the air-equivalence band are allowed at the global level:
    complete per-row CSV values may override them. The final row-wise
    admission decision is made by _prepare_points.
    """
    while True:
        a = ask(f'{question}: ').strip().lower()
        if a == '' or a in ('air', 'a'):
            return 'air', None
        try:
            value = float(a)
        except ValueError:
            print("  enter a number, or leave blank for 'air'")
            continue
        if not value > 0:
            print('  must be positive')
            continue
        if abs(value / anchor - 1.0) > config.AIR_EQUIVALENCE_TOL:
            print(f'  outside the global air-equivalence band (±'
                  f'{config.AIR_EQUIVALENCE_TOL:.0%}); rows without an explicit '
                  'per-row override will be marked Admitted=false')
        return 'custom', value


def ask_positive_or_none(question):
    """Ask for a positive number; blank omits the value (returns None)."""
    while True:
        a = ask(f'{question}: ').strip()
        if a == '':
            return None
        try:
            value = float(a)
        except ValueError:
            print('  enter a number, or leave blank to skip')
            continue
        if not value > 0:
            print('  must be positive')
            continue
        return value


def matching_src_models(stem):
    """src_models ids whose name overlaps the CSV stem (case/punctuation-insensitive).

    E.g. stem 'ergun1952_dry' matches 'ergun1952pressure'; bidirectional
    containment guards against stems that embed the model name either way.
    """
    norm = lambda s: ''.join(ch for ch in s.lower() if ch.isalnum())
    s = norm(stem)
    return [m['name'] + 'pressure' for m in config.src_models
            if (b := norm(m['name'])) and (b in s or s in b)]


def ask_sigma_value(question):
    """Ask for a ±2σ accuracy: blank → (None, None); '2%' → ('pct', 2.0);
    plain number → ('abs', value)."""
    while True:
        a = ask(f'{question}: ').strip()
        if a == '':
            return None, None
        is_pct = a.endswith('%')
        if is_pct:
            a = a[:-1].strip()
        try:
            value = float(a)
        except ValueError:
            print('  enter a number (optionally with % suffix), or leave blank to skip')
            continue
        if not value > 0:
            print('  must be positive')
            continue
        return ('pct' if is_pct else 'abs'), value


def resolve_sigma_pct(pct, canon, unit, df):
    """Resolve a percent accuracy to YAML sigma storage.

    'fs' → absolute value in the parameter unit. 'reading' for ΔP → relative
    output uncertainty stored under ΔP_rel (fraction of each measured value).
    For input parameters, 'reading' keeps the conservative conversion at
    the largest CSV value. Returns (sigma_key, value, provenance), or
    (None, None, None) when unresolved.
    """
    while True:
        basis = ask(f'      {pct:g}% of [fs/reading]: ').strip().lower()
        if basis in ('fs', 'f'):
            fs = ask_positive_or_none(f'      full scale [{unit}]')
            if fs is None:
                return None, None, None
            return canon, pct / 100 * fs, \
                f'±{pct:g}% of full scale {fs:g} {unit}'
        if basis in ('reading', 'r'):
            if canon == 'ΔP':
                return 'ΔP_rel', pct / 100, \
                    f'±{pct:g}% of reading per point (relative fraction)'
            if canon not in df.columns:
                print('      CSV has no such column — % of reading cannot be derived;')
                print('      enter an absolute value or use the FS basis.')
                return None, None, None
            scale = 1e3 if unit == 'mm' else 1.0
            mx = float(df[canon].max()) * scale
            return canon, pct / 100 * mx, \
                f'±{pct:g}% of reading at max {mx:g} {unit} (conservative)'
        print("      answer 'fs' or 'reading'")


def write_admitted_column(csv_path, raw_df, audit):
    """Add/update Admitted=true|false for every evaluated CSV data row.

    raw_df is the frame returned by validate_headers. Comment and physically
    blank lines are preserved; delimiter-only/NaN separator rows stay blank
    because _prepare_points excludes them from its audit.
    """
    with open(csv_path, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.reader(f))
    if not rows:
        raise ValueError(f'{csv_path}: empty CSV')

    def is_comment(row):
        return bool(row) and row[0].startswith('#')

    def is_blank(row):
        # pandas skips a whitespace-only physical line, but keeps delimiter
        # rows such as ',,,,,,' as all-NaN data rows.
        return not row or (len(row) == 1 and not row[0].strip())

    header_i = next((i for i, row in enumerate(rows)
                     if not is_comment(row) and not is_blank(row)), None)
    if header_i is None:
        raise ValueError(f'{csv_path}: no header row')
    header = rows[header_i]
    try:
        pos = [h.strip() for h in header].index('Admitted')
    except ValueError:
        pos = len(header)
        header.append('Admitted')
    data_rows = [i for i in range(header_i + 1, len(rows))
                 if not is_comment(rows[i]) and not is_blank(rows[i])]
    # raw_df.index is a contiguous RangeIndex in file order; enumerate its
    # labels to map each evaluated row to its physical CSV record.
    physical = {df_i: data_rows[k] for k, df_i in enumerate(raw_df.index)
                if k < len(data_rows)}
    for row_i in data_rows:
        if len(rows[row_i]) <= pos:
            rows[row_i].extend([''] * (pos + 1 - len(rows[row_i])))
        rows[row_i][pos] = ''
    for df_i, (ok, reason) in audit.items():
        row_i = physical.get(df_i)
        if row_i is None:
            continue
        rows[row_i][pos] = 'true' if ok and not reason else 'false'
    with open(csv_path, 'w', encoding='utf-8', newline='') as f:
        csv.writer(f).writerows(rows)


def list_candidate_csvs(data_dir=None):
    """CSV files under data_dir without a matching .yaml yet ('_'-prefixed ignored)."""
    data_dir = data_dir or _CORPUS
    if not os.path.isdir(data_dir):
        return []
    return [f for f in sorted(os.listdir(data_dir))
            if f.endswith('.csv') and not f.startswith('_')
            and not os.path.exists(os.path.join(data_dir, f[:-4] + '.yaml'))]


def validate_headers(path, facility_id):
    """Strict header/unit validation mirroring load_corpus. Returns cleaned df."""
    raw = pd.read_csv(path, encoding='utf-8-sig', comment='#')
    df = _clean_columns(raw)
    missing = [c for c in _INPUT_NAMES + ['ΔP'] if c not in df.columns]
    if missing:
        raise ValueError(f'input columns {missing} are required '
                         f'(constant values can be declared in the dialog/YAML)')
    return df


def _b(x):
    return 'true' if x else 'false'


def _yaml_str(s):
    return "'" + str(s).replace("'", "''") + "'"


def render_yaml(dataset_id, meta, v_complete, v_plot):
    """Render the dataset YAML with provenance comments."""
    L = []
    a = L.append
    a(f'# {dataset_id}.yaml — generated by _exp_data_processor.py on {date.today().isoformat()}')
    facility = meta['facility_id']
    if facility != dataset_id:
        a(f'# dataset_id = {dataset_id} (YAML↔CSV link); facility_id (physical) = {facility}')
    a('')
    a(f'facility_id: {facility}   # physical facility identity (groups datasets from the same rig)')
    a("fitted_models: [%s]   # REQUIRED: ids (<name>pressure from config.py src_models) of source models fitted on this dataset; [] = none" %
      ', '.join(meta['fitted_models']))
    a(f'source: {_yaml_str(meta["source"])}')
    a('')
    a(f'source_kind: {meta["source_kind"]}')
    a(f'velocity_state: {meta["velocity_state"]}   # plane where U_s was measured; inlet requires T_G')
    if meta.get('gas_state'):
        a('gas_state:   # global conditions, uniform across the dataset')
        gs = meta['gas_state']
        if 'P_out' in gs:
            a(f'  P_out: {gs["P_out"]:g}   # Pa abs; P_in = P_out + ΔP derived per row (inlet state)')
        if 'T_G' in gs:
            a(f'  T_G: {gs["T_G"]:g}   # °C; default for rows without T_G cell '
              f'(admission band ±{config.T_REF_ADMISSION_TOL:g} °C)')
        if 'rho_G' in gs:
            a(f'  rho_G: {gs["rho_G"]:g}   # kg/m3; rows outside ±'
              f'{config.AIR_EQUIVALENCE_TOL:.0%} air band excluded unless overridden per row')
        if 'mu_G' in gs:
            a(f'  mu_G: {gs["mu_G"]:g}   # Pa·s; rows outside ±'
              f'{config.AIR_EQUIVALENCE_TOL:.0%} air band excluded unless overridden per row')
    cf = meta['completeness_flags']
    a('')
    a('completeness_flags:')
    a(f'  {"sphericity_estimated:".ljust(30)}{_b(cf["sphericity_estimated"]):<6}# {PEN_SPHERICITY_NOT_REPORTED:g} penalty')
    a(f'  {"void_fraction_estimated:".ljust(30)}{_b(cf["void_fraction_estimated"]):<6}# max(0.3, 6 D_p/D) penalty per point')
    if meta['plot_flags'] is not None:
        pf = meta['plot_flags']
        a('plot_flags:')
        a(f'  {"low_resolution:".ljust(30)}{_b(pf["low_resolution"]):<6}# {PEN_PLOT_LOW_RESOLUTION:g} penalty')
        a(f'  {"overlapping_symbols:".ljust(30)}{_b(pf["overlapping_symbols"]):<6}# {PEN_PLOT_OVERLAPPING_SYMBOLS:g} penalty')
    a(f'v_instr: {meta["v_instr"]:g}   # declarative instrumentation quality')
    v_instr_eff = meta['v_instr']
    if 'ΔP' in meta['sigma']:
        # Reuse the loader's parser so sigma_format cannot drift. Relative
        # ΔP accuracy affects the vote gate, not this Pa-floor refinement.
        sigma_1s = _parse_sigma(meta)
        sig_dp_1s = sigma_1s['ΔP']
        repro_dp = config.SIGMA_OUTPUT_FLOOR_1SIGMA['ΔP']
        ratio = repro_dp / sig_dp_1s if sig_dp_1s > 0 else float('inf')
        v_instr_eff = max(0.5, min(ratio, meta['v_instr']))
        a(f'# v_instr refined at load by ΔP accuracy: {v_instr_eff:g} '
          f'(1σ = {sig_dp_1s:g} Pa, repro floor {repro_dp:g} Pa, '
          f'tier {meta["v_instr"]:g})')
    a('')
    if meta['plot_flags'] is not None:
        a(f'plot_penalties: v_plot = {v_plot:.2f}')
    a(f'complete_penalties: v_complete = {v_complete:.2f} (median across points'
      + (f'; {meta["vc_label"]}' if meta.get('vc_label') else '') + ')')
    if meta['sigma']:
        a('')
        a("sigma_format: '2sigma'   # sigma values below are ±2σ (~95% coverage) spec-sheet tolerances")
        a('sigma:   # ±2σ; lengths mm, U_s m/s, ΔP Pa, ΔP_rel fraction of reading')
        prov = meta.get('sigma_prov', {})
        for k, v in meta['sigma'].items():
            a(f'  {k}: {v:g}   # {prov.get(k, _SIGMA_HINTS.get(k, ""))}')
    a('')
    a(f'# dataset quality multiplier (v_E) ≈ {v_complete * v_plot * v_instr_eff:.3f}')
    return '\n'.join(L)


def run_dialog(df, dataset_id, facility):
    """Q2..Q9. Returns (meta, preview_text)."""
    while True:
        # Q2 — velocity measurement plane
        print('\nQ2. Velocity measurement plane:')
        print('  outlet — vented outlet or downstream section; reduced with P_out')
        print('  inlet  — upstream supply line (MFC/rotameter); reduced with P_in = P_out + ΔP')
        while True:
            a = ask('  [outlet]: ').lower()
            if a == '':
                velocity_state = 'outlet'
                break
            if a in ('outlet', 'out'):
                velocity_state = 'outlet'
                break
            if a in ('inlet', 'in'):
                velocity_state = 'inlet'
                break
            print("  answer 'outlet' or 'inlet'")

        # Q3 — global gas-state defaults (explicit per-row CSV values win).
        # Ask only when the global is actually needed: column absent or at
        # least one non-empty row has a blank cell.
        gas_state = {}
        has_data = ~df.isna().all(axis=1)

        def needs_global(column):
            return column not in df.columns or bool(
                df.loc[has_data, column].isna().any())

        print('\nQ3. Global gas state (YAML defaults; a non-empty CSV cell overrides the global for that row):')
        if not needs_global('P_out'):
            print('  P_out: per-row column is complete — no global value requested')
        else:
            gas_state['P_out'] = ask_number(
                '  Q3.1 Uniform outlet pressure P_out [Pa abs]', default=config.P_ATM,
                check=_positive)
        # Empty T/rho/mu cells inherit this global, which may intentionally
        # be out of band. _prepare_points makes the final row-wise decision.
        if not needs_global('T_G_in'):
            print('  T_G: per-row column is complete — no global value requested')
        else:
            row_note = (' (used only for empty T_G cells)'
                        if 'T_G_in' in df.columns else '')
            gas_state['T_G'] = ask_number(
                f'  Q3.2 Gas temperature T_G [°C]{row_note}', default=_REF_T_C,
                check=_temperature_c)
            if abs(gas_state['T_G'] - _REF_T_C) > config.T_REF_ADMISSION_TOL:
                print(f'  outside the ±{config.T_REF_ADMISSION_TOL:g} °C reference band; '
                      'rows inheriting this value will be marked Admitted=false')
        if not needs_global('ρ_G'):
            print('  rho_G: per-row column is complete — no global value requested')
        else:
            row_note = (' (used only for empty rho_G cells)'
                        if 'ρ_G' in df.columns else '')
            kind, value = ask_gas_property(
                f'  Q3.3 Gas density rho_G [kg/m3] [standard air]{row_note}',
                config.RHO_REF)
            if kind != 'air':
                gas_state['rho_G'] = value
        if not needs_global('μ_G'):
            print('  mu_G: per-row column is complete — no global value requested')
        else:
            row_note = (' (used only for empty mu_G cells)'
                        if 'μ_G' in df.columns else '')
            kind, value = ask_gas_property(
                f'  Q3.4 Gas dynamic viscosity mu_G [Pa·s] [standard air]{row_note}',
                config.MU_REF)
            if kind != 'air':
                gas_state['mu_G'] = value
        gas_state = {k: v for k, v in gas_state.items() if v is not None}

        # Q4 — citation
        while True:
            print('\nQ4. Source citation (multi-line or DOI; finish with a blank line):')
            lines = []
            while True:
                line = ask('  > ')
                if line == '':
                    break
                lines.append(line)
            source = ' '.join(lines).strip()
            if source:
                break
            print('  citation is required.')

        # Q5 — fitted models (leakage declaration); CSV stem pre-matches src_models
        print("\nQ5. Source models fitted on these points (leakage exclusion); "
              "comma-separated IDs from config.py src_models, e.g. 'ergun1952pressure'.")
        matches = matching_src_models(dataset_id)
        default_hint = '[1]' if matches else '[None]'
        if matches:
            print('  candidates matching the CSV name:')
            for i, mid in enumerate(matches, 1):
                print(f'  [{i}] {mid}')
            print(f'  [{len(matches) + 1}] None')
        while True:
            raw = ask(f'  fitted_models {default_hint}: ')
            models = [s.strip() for s in raw.split(',') if s.strip()]
            if matches and (raw == '' or raw.isdigit()):
                if raw == '':
                    models = [matches[0]]
                else:
                    i = int(raw)
                    if 1 <= i <= len(matches):
                        models = [matches[i - 1]]
                    elif i == len(matches) + 1:
                        models = []
                    else:
                        print(f'  enter a number in 1..{len(matches) + 1} or model IDs')
                        continue
            elif raw.lower() in ('none', 'n'):
                models = []
            try:
                fitted = parse_fitted_models(models, facility)
                break
            except ValueError as exc:
                print(f'  {exc}')

        # Q6 — source kind
        while True:
            a = ask('\nQ6. What is the source of this dataset? [table/plot] ').lower()
            if a in ('t', 'table'):
                source_kind = 'table'
                plot_flags = None
                break
            if a in ('p', 'plot'):
                source_kind = 'plot'
                break
            print("  answer 'table' or 'plot'")
        if source_kind == 'plot':
            plot_flags = {
                'low_resolution': yes_no('Q6.1. Is the plot of low resolution / blurry?'),
                'overlapping_symbols': yes_no('Q6.2. Are there overlapping symbols on the plot?'),
            }

        # Q7 — instrumentation quality
        def _instr_range(v):
            if not 0.0 <= v <= 1.0:
                raise ValueError('enter a number in [0, 1]')
        v_instr = ask_number(
            '\nQ7. Instrumentation quality v_instr '
            '(1.0 = lab-grade, 0.8 = typical industrial, 0.5 = techniques or sensors unstated)',
            check=_instr_range)

        # Q8 — completeness flags (per-point v_complete auto-derived at load)
        print('\nQ8. Completeness flags:')
        sphericity_estimated = yes_no(
            'Q8.1. Particle sphericity not reported (estimated from its shape)?')
        void_fraction_estimated = yes_no(
            'Q8.2. Void fraction not reported (estimated from particle shape)?')
        # Rows with missing D_p/D will be dropped at import; exclude them from
        # the penalty preview (np.maximum propagates NaN otherwise).
        dp = pd.to_numeric(df['D_p'], errors='coerce').to_numpy(float)
        dcol = pd.to_numeric(df['D'], errors='coerce').to_numpy(float)
        vf_valid = np.isfinite(dp) & np.isfinite(dcol) & (dcol > 0)
        vf_pen = np.full(len(df), np.nan)
        vf_pen[vf_valid] = np.maximum(PEN_VF_FLOOR, 6.0 * dp[vf_valid] / dcol[vf_valid])
        if void_fraction_estimated:
            if vf_valid.any():
                lo, hi = float(vf_pen[vf_valid].min()), float(vf_pen[vf_valid].max())
                pen_txt = f'{lo:g}' if lo == hi else f'{lo:g}–{hi:g}'
                print(f'  void-fraction penalty max(0.3, 6 D_p/D) = {pen_txt} per point.')
            else:
                print('  note: no rows with finite D_p and D — the penalty applies only')
                print('  to points that survive import.')

        # Q9 — measurement accuracies, one sub-question per parameter
        print('\nQ9. Measurement accuracies as ±2σ values (absolute or percents).')
        sigma_order = [
            ('D_p', 'Particle size D_p', 'mm'),
            ('D', 'Column diameter D', 'mm'),
            ('L', 'Bed length L', 'mm'),
            ('U_s_G_in', 'Superficial velocity U_s', 'm/s'),
            ('phi_s', 'Sphericity ϕ_s', '-'),
            ('ε', 'Void fraction ε', '-'),
            ('ΔP', 'Pressure gauge ΔP', 'Pa'),
        ]
        sigma = {}
        sigma_prov = {}
        for i, (canon, label, unit) in enumerate(sigma_order, 1):
            kind, value = ask_sigma_value(f'  Q9.{i} {label} [{unit}] [Unknown]')
            if kind is None:
                continue
            if kind == 'abs':
                sigma[canon] = value
            else:
                key, v, prov = resolve_sigma_pct(value, canon, unit, df)
                if v is not None:
                    sigma[key] = v
                    sigma_prov[key] = prov

        meta = {
            'facility_id': facility,
            'fitted_models': fitted,
            'source': source,
            'data_kind': 'exp',
            'source_kind': source_kind,
            'velocity_state': velocity_state,
            'gas_state': gas_state,
            'plot_flags': plot_flags,
            'v_instr': v_instr,
            'completeness_flags': {
                'sphericity_estimated': sphericity_estimated,
                'void_fraction_estimated': void_fraction_estimated,
            },
            'sigma_format': '2sigma',
            'sigma': sigma,
            'sigma_prov': sigma_prov,
        }

        # Full import dry-run: per-row gas bands, completeness, P_out
        # uniformity and velocity-state requirements.
        try:
            result = _prepare_points(df.copy(), meta, meta['facility_id'],
                                     return_audit=True)
            X, Y, eps_flow, dropped, audit = result
        except ValueError as exc:
            print(f'\n{_ANSI_BOLD}{_ANSI_RED}ABORT:{_ANSI_RESET} import validation failed: {exc}')
            if not yes_no('Re-edit the answers?', default=True):
                sys.exit('Aborted.')
            continue
        meta['row_audit'] = audit
        n_admitted = len(X) if X is not None else 0
        if n_admitted == 0:
            print(f'\n{_ANSI_BOLD}{_ANSI_RED}DATASET NOT ADMITTED:{_ANSI_RESET} '
                  'no non-empty row passed the gas-band/completeness checks.')
            shown = 0
            for idx, (ok, reason) in audit.items():
                if shown >= 8:
                    print('  … (further rows omitted)')
                    break
                print(f'  CSV row {idx + 2}: {reason or "not admitted"}')
                shown += 1
            print('  Fix the global values or add per-row T_G/rho_G/mu_G overrides.')
            if yes_no('Re-edit the answers?', default=True):
                continue
            sys.exit('Aborted — no YAML written.')
        usable = n_admitted
        paren = (f' ({dropped} not admitted: gas bands, missing inputs/ΔP, '
                 f'or Admitted=false)') if dropped else ''
        if dropped > 0.01 * usable:
            print(f'\n  import dry-run OK: {usable} usable points'
                  f'{_ANSI_BOLD}{_ANSI_RED}{paren}{_ANSI_RESET}')
        else:
            print(f'{_ANSI_DGREEN}\n  import dry-run OK: {usable} usable points'
                  f'{paren}{_ANSI_RESET}')

        plot_pen = (bool(plot_flags and plot_flags['low_resolution']) * PEN_PLOT_LOW_RESOLUTION
                    + bool(plot_flags and plot_flags['overlapping_symbols']) * PEN_PLOT_OVERLAPPING_SYMBOLS)
        v_plot = max(1.0 - plot_pen, V_PLOT_FLOOR)
        base = 1.0 - (PEN_SPHERICITY_NOT_REPORTED if sphericity_estimated else 0.0)
        if void_fraction_estimated and vf_valid.any():
            vc_pts = np.maximum(base - vf_pen[vf_valid], V_COMPLETE_FLOOR)
            lo, hi = float(vc_pts.min()), float(vc_pts.max())
            meta['vc_label'] = f'per-point {lo:.2f}–{hi:.2f}' if lo != hi else ''
        else:
            vc_pts = np.full(len(df), max(base, V_COMPLETE_FLOOR))
        v_complete = float(np.median(vc_pts))
        preview = render_yaml(dataset_id, meta, v_complete, v_plot)
        return meta, preview


def main():
    # --report [out_dir]: write the corpus import report, no questionnaire.
    ap = argparse.ArgumentParser(
        description='Generate exp_data dataset metadata (interactive) or write '
                    'the corpus import report (--report).')
    ap.add_argument('--report', nargs='?', const=None, default=False, metavar='OUT_DIR',
                    help='load the corpus and write the import report '
                         '(default: reports/exp_data), then exit')
    args = ap.parse_args()
    if args.report is not False:
        datasets = load_corpus()
        layer = ExpDataLayer(datasets)
        out = args.report or os.path.join(_REPO_ROOT, 'reports', 'exp_data')
        os.makedirs(out, exist_ok=True)
        rows = layer.report_rows()
        pd.DataFrame(rows).to_csv(os.path.join(out, 'corpus_import.csv'), index=False)
        lines = ['# Experimental Data Import Report\n',
                 f'Datasets: {len(datasets)}; points: {len(layer.X)}; '
                 f'physical facilities: {len(layer.facility_ids)}.\n',
                 '| Facility | Dataset | Kind | N | v_E | w_E |',
                 '|---|---|---|---:|---:|---:|']
        for r in rows:
            lines.append(f"| {r['facility_id']} | {r['dataset_id']} | {r['data_kind']} "
                         f"| {r['n_points']} | {r['v_E']:.3f} | {r['support_weight']:.3f} |")
        if not datasets:
            lines.append('| — | — | — | 0 | — | — |')
        md = os.path.join(out, 'README.md')
        with open(md, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines) + '\n')
        print(f'Corpus import report written to {md}')
        return

    print('experimental data processor — generates <dataset_id>.yaml next to a '
          'measurement CSV\n')
    cands = list_candidate_csvs()
    if cands:
        print(f'CSV files under {_CORPUS}/ without metadata yet:')
        for i, c in enumerate(cands, 1):
            print(f'  [{i}] {c}')
    else:
        print(f'No unpaired CSV files under {_CORPUS}/ — type a file name anyway.')

    df = None
    while True:
        name = ask('\nQ1. CSV file (number or name): ')
        if not name:
            continue
        if cands and name.isdigit():
            i = int(name)
            if not 1 <= i <= len(cands):
                print(f'  enter a number in 1..{len(cands)} or a file name')
                continue
            base = cands[i - 1]
        else:
            base = os.path.basename(name.replace('\\', '/'))
        stem, ext = os.path.splitext(base)
        if ext == '':
            base = stem + '.csv'
        if stem.startswith('_'):
            print("  '_'-prefixed files are ignored by the loader; choose another name.")
            continue
        path = os.path.join(_CORPUS, base)
        if not os.path.isfile(path):
            print(f'  {path} not found.')
            continue
        yaml_path = os.path.join(_CORPUS, stem + '.yaml')
        if os.path.exists(yaml_path):
            print(f'  {stem}.yaml already exists — remove or rename it first '
                  '(the processor never overwrites metadata).')
            continue
        # Q1.5b — physical facility identity override
        facility = stem
        override = ask(
            f"\nQ1.5b. Facility ID (experimental setup or software configuration; "
            f"might be shared) [{stem}]: ").strip()
        if override:
            facility = override
        try:
            df = validate_headers(path, facility)
        except (ValueError, OSError) as exc:
            print(f'  {_ANSI_BOLD}{_ANSI_RED}ABORT:{_ANSI_RESET} {exc} — choose another file '
                  'or fix the header units.')
            continue
        break

    dataset_id = stem

    while True:
        meta, preview = run_dialog(df, dataset_id, facility)
        print('\n' + '─' * 72)
        print(preview.splitlines()[0])
        a = ask(f'\nQ10. Write {yaml_path}? [Y/n/edit]: ').strip().lower()
        if a in ('e', 'edit'):
            a = 'e'
        if a in ('', 'y', 'yes'):
            try:
                write_admitted_column(path, df, meta['row_audit'])
                with open(yaml_path, 'w', encoding='utf-8') as f:
                    f.write(preview + '\n')
            except OSError as exc:
                print(f'  ERROR: could not write admission audit/YAML: {exc}')
                continue
            print(f'\nUpdated {os.path.basename(path)}: Admitted column written')
            print(f'Wrote {yaml_path}')
            print('Reminder: run --report to confirm the corpus still loads.')
            break
        if a in ('n', 'no'):
            print('Aborted — nothing written.')
            break
        # 'e' → re-run the dialog


if __name__ == '__main__':
    main()
