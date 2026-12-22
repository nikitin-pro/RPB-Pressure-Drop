# Overview

<!-- Mockup: skeleton only, no contents list — navigation is via the sidebar. -->

[![DOI](https://zenodo.org/badge/DOI.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)

A computational framework for pressure drop estimation in dry randomly packed beds.

## The problem

Since 1937, dozens of semi-empirical correlations have been proposed for pressure drop in packed beds. Each claims its own validity range, but these ranges rarely agree: review studies report inconsistent and poorly overlapping coverage, and the correlations themselves are typically validated only by their authors against limited or cherry-picked data. As a result, an engineer cannot tell which part of the design space a given correlation actually covers reliably — or where no trustworthy model exists at all.

## The approach

The framework does not introduce a new correlation. Instead, it cross-checks the existing ones against each other and against experimental data:

1. **Cross-validation** — 49 semi-empirical correlations are scored over a 6-dimensional design space (bed diameter and length, particle diameter and sphericity, void fraction, superficial velocity) sampled at $2^{22}$ Sobol points, using physical coherence checks and agreement with 2339 experimental data points. See [Cross-Validation](PD-Cross-Validation).
2. **Gap detection** — regions where no model passes the validity threshold are mapped by a decision tree into human-readable blind-spot definitions. See [Gap Detection](PD-Gap-Detection).
3. **Composite surrogate** — a final neural-network model trained on champion predictions and experimental data serves pressure drop together with its validity everywhere in the design space. See [Composite Surrogate Model](PD-Composite-Surrogate).

## What you get

- **Model reliability scores** — every correlation graded by physical coherence, verified coverage, and independent experimental support (only 45.2% of the design space is reliably covered by the surviving champion models).
- **Blind-spot rules** — actionable, human-readable definitions of the uncovered regions, e.g. $\phi_s \le 0.8$ AND $Re_m < 675$.
- **A trained surrogate** — one fast model that predicts pressure drop with an embedded trust signal, available at a [dedicated web interface](https://framework.nikitin-pro.ru/rpb-dry/).
- **Reproducible pipeline artifacts** — the full open-source repository with datasets, model implementations, and reports, open to curated contribution.

## License

This project is licensed under the Apache 2.0 License — see the [LICENSE.txt](https://github.com/nikitin-pro/RPB-Pressure-Drop/blob/main/LICENSE.txt) file for details.

## Citation

If you use this framework in your research, please cite as follows:

> Nikitin, M. (2026). Cross-validation framework for dry randomly packed beds (Version milestone). Zenodo. DOI: [XXXXXXX](https://doi.org/10.5281/zenodo.20756923)
