# Contributing Experimental Data

How to add a measured dataset to the ground-truth corpus.

## Scope

Dry, non-fluidized packed-bed pressure drop only:

- output: gas-side `ΔP` [Pa];
- gas: air-equivalent on a per-row resolved basis — $`|\rho_G/\rho_\text{air}-1|\le0.05`$ and $`|\mu_G/\mu_\text{air}-1|\le0.05`$, with $`|T_G-25\,^\circ\text{C}|\le10\,^\circ\text{C}`$;
- outlet pressure uniform across the series (atmospheric venting is the usual case).

## File format

Each contribution is **two files with the same stem** in `exp_data/`:

- `your_dataset.csv` — measurement points;
- `your_dataset.yaml` — metadata.

The stem becomes the `dataset_id`; the YAML `facility_id` identifies the physical rig (shared across datasets from the same rig). Files starting with `_` are not loaded. A skeleton is at `exp_data/_TEMPLATE.csv`.

**Required columns** (six inputs + output), each with a unit suffix (e.g. `D_p [mm]`, `ΔP [kPa]`): `D`, `L`, `D_p`, `ϕ_s`, `ε`, `U_s`, `ΔP`. Units are parsed and converted to base SI; a missing/incompatible unit aborts import (no implicit fallback). Dimensionless columns use `[-]`.

**Optional auxiliary columns:** `G_m`, `G_v` (flow rates), `A_cs`, `P_in`, `P_out`, `T_G`, `rho_G`, `mu_G`, `Admitted`. Unknown columns (notes, run codes, material labels) are silently ignored. Rows missing required inputs or `ΔP` are dropped.

## Interactive setup

Place the CSV in `exp_data/`, then run:

```bash
.venv/bin/python exp_data/_exp_data_processor.py
```

The processor lists CSVs without a matching YAML; select one. It asks for `facility_id`, velocity measurement plane (`inlet`/`outlet`), global gas state, citation, fitted models, source kind, instrumentation/completeness flags, and sensor accuracies. It dry-runs the full import (header units, per-row gas admission, completeness, `P_out` uniformity) before the write decision, then `[Y]` writes the `Admitted` column and YAML / `[n]` aborts / `[e]` re-edits.

## Measurement accuracies

The generated YAML uses `sigma_format: '2sigma'` (every value is a ±2σ tolerance). Absolute (`ΔP: 10` Pa) and relative (`ΔP_rel: 0.02`) tolerances may both be declared and are combined in quadrature. A model–measurement discrepancy within 2σ casts neither a corroborating nor a contradicting vote.

## Validation

```bash
.venv/bin/python exp_data/_exp_data_processor.py --report
```

Writes `reports/exp_data/README.md` (dataset table with point counts and quality factors) and `reports/exp_data/corpus_import.csv`. A hard-requirement violation raises an error naming the file and facility — fix the metadata rather than bypassing the check.

## Quality checklist

- [ ] CSV and YAML share a stem in `exp_data/`.
- [ ] All six inputs and `ΔP` present; units explicit; values per measured row.
- [ ] `facility_id` matches the physical rig across its datasets/papers.
- [ ] `fitted_models` complete with registered ids (`[]` if none).
- [ ] Full citation and verified DOI/URL in `source`.
- [ ] `velocity_state` correct; `T_G` declared for `inlet`.
- [ ] `P_out` uniform; retained rows satisfy the temperature and density/viscosity bands.
- [ ] `sigma` matches `sigma_format`; plot/completeness penalties flagged truthfully.
- [ ] `--report` loads the dataset; retained count matches the source after documented exclusions.
- [ ] Redistribution of the published data is permitted and attributed.
