# Contributing Simulation Data

How to add a CFD dataset to the ground-truth corpus.

## Admission requirement

A CFD dataset must declare the experimental rigs it was validated against, together with a quantitative validation metric (relative error % or $`R^2`$) reported in the original publication. Numerical results without experimental validation are rejected; validation against other simulations does not count.

## File format

The same CSV + YAML pair as [experimental data](PD-Contributing-Experimental-Data) (shared stem in `exp_data/`, required columns with unit suffixes, optional auxiliary columns, unknown columns ignored), plus simulation-specific metadata in the YAML:

- solver / discretization summary (the simulation configuration that defines the facility identity);
- the list of validated experimental rigs (validation scope);
- the reported validation metrics per rig.

The gas-state admission bands and per-row override order are identical to experimental data.

## Independence bookkeeping

The CFD dataset and all rigs used for its validation form one linked evidence component; shared validation links merge components transitively. Each rig/simulation configuration is capped at one vote, and a component at its number of distinct physical rigs (declared validation rigs absent from the corpus still count toward the cap; CFD configurations add no rig capacity). For a model's experimental-accuracy evaluation, the CFD dataset is excluded when any direct entry in its validation scope belongs to that model's excluded facility set (fitted datasets and same-facility siblings).

## Validation and checklist

Run the data processor and `--report` as for experimental data; confirm the dataset loads and the retained point count matches the source.

- [ ] CSV + YAML share a stem; required columns and units present.
- [ ] Validated rigs declared with quantitative metrics from the publication.
- [ ] Facility identity reflects the simulation configuration.
- [ ] `fitted_models` complete; full citation and verified DOI/URL.
- [ ] Gas-state bands satisfied on resolved rows; `P_out` uniform.
- [ ] `--report` loads cleanly; redistribution permitted and attributed.
