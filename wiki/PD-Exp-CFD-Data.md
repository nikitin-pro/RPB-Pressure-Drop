# Experimental and CFD Data

Experimental measurements and validated CFD results are the ground truth of the cross-validation. This page explains, in plain language, what data is accepted and why.

## Why data quality matters

Experimental measurements and validated CFD results are the ground truth against which every correlation is judged. All downstream scores — coverage reliability, experimental accuracy, and champion selection — are built on this data, so a low-quality dataset silently degrades every result that depends on it. Each incoming dataset therefore passes preliminary checks (including redundancy resolution, e.g. cross-checking velocity against flow rate) and a quality-estimation routine before admission.

## Quality factors

Dataset trust is scored as a product of independent penalty factors, each capturing a different way data can be unreliable:

- **Synthetic penalty** — data recovered from smooth fitted curves rather than raw measurements, discounted by the fit's goodness of fit.
- **Completeness penalty** — assumptions or derivations used to fill in missing operating or design parameters (e.g. sphericity or void fraction estimated from particle shape).
- **Plot digitization penalty** — non-tabulated data read off figures, penalized for low resolution or overlapping data symbols.
- **Instrumentation penalty** — provenance-based: sensor fidelity for experimental data, demonstrated validation quality for CFD.
- **Inconsistency penalty** — cross-checks of physically redundant measured pairs (e.g. velocity vs. flow rate) that ought to agree.

## Admission rules

Only dry, non-fluidized packed beds are admitted, with gas-side pressure drop as the output. The gas must be air-equivalent — density and viscosity within ±5% of reference air — at atmospheric pressure and 25 °C. CFD datasets carry an extra requirement: they must declare the experimental rigs they were validated against, together with a quantitative validation metric (relative error or $`R^2`$). Numerical results without experimental validation are rejected, and validation against other simulations does not count.

## Counting and independence

Validation evidence is counted per physical rig or simulation configuration, not per paper: one paper drawing on several facilities provides several independent validations, while one rig re-published across several papers counts once. A CFD dataset and the rigs used to validate it form a single linked evidence component. To prevent leakage, datasets a model was fitted on, same-facility siblings, and CFD proxies validated against excluded rigs are removed from that model's experimental-accuracy evaluation.

## Experimental datasets

The current corpus comprises the datasets below (2339 points in total). The trust score aggregates the quality factors above; the full per-factor breakdown is in the [advanced version](PD-Method-Data).

| Dataset | Points | Trust score |
|---|---|---|
| [Foumeny et al. (1993)](https://doi.org/10.1016/0017-9310(93)80028-S) | 18 | 0.08 |
| [Foumeny et al. (1993)](https://doi.org/10.1016/0017-9310(93)80028-S) | 54 | 0.04 |
| [Raichura (1999)](https://doi.org/10.1080/089161599269627) | 52 | 0.72 |
| [Çarpinlioğlu & Özahi (2008)](https://doi.org/10.1016/j.powtec.2008.01.027) | 48 | 1.00 |
| [Cheng (2011)](https://doi.org/10.1016/j.powtec.2011.03.026) | 45 | 0.35 |
| [Xu et al. (2026)](https://doi.org/10.1016/j.powtec.2025.121784) | 107 | 0.80 |
| [Nikitin et al. (2026)](https://doi.org/10.1103/4xnq-mztf) | 2015 | 0.80 |



---

> **Advanced version:** the full treatment — validity factor definition, penalty table, per-row gas-state admission and override order — is in [Method: Experimental and Simulation Data](PD-Method-Data), including all equations, figures, and nomenclature.
