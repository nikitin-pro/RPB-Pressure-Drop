# Dataset Generation

How the framework builds the synthetic dataset on which all models are evaluated.

## The design space

The framework explores a six-dimensional design space covering the geometry and operating conditions of a randomly packed bed:

| Parameter | Range | Units |
|---|---|---|
| Bed diameter | 0.05 – 5 | m |
| Bed length | 1 – 100 × bed diameter | m |
| Particle diameter | bed diameter / 500 – / 1.5 | m |
| Particle sphericity | 0.5 – 1 | — |
| Bed void fraction | 0.36 – 0.7 | — |
| Superficial gas velocity | 0.01 – 5 | m/s |

Bed length and particle diameter are expressed relative to the bed diameter so that only manufacturable geometries are sampled; absolute cuts (length 0.1–10 m, particle diameter 2–50 mm) remove the rest. Gas properties are fixed at a reference state (air at 25 °C and atmospheric pressure) and do not add dimensions.

**Sampling.** The space is filled with a scrambled Sobol sequence — a quasi-random, low-discrepancy sample that spreads points evenly without the clumping and gaps of plain random sampling. The sample size is a power of two and can be grown incrementally; points outside the manufacturable bounds are dropped, leaving the *considered* design space on which all statistics are reported.

**Why quasi-random sampling.** Even space-filling matters twice over: it gives the surrogate training data that covers the whole operating envelope, and it makes coverage statistics honest — a region is judged by whether models actually cover it, not by whether random points happened to land there.

**Baseline solution.** Every source model is evaluated at every design point, producing a matrix of pressure-drop predictions — the baseline solution. This matrix is what the cross-validation, gap detection, and surrogate stages operate on. See [Source Models](PD-Source-Models) for the ensemble.

---

> **Advanced version:** the full treatment — scaling regimes, parameter mapping equations, Sobol exponent selection, refinement-level convergence criteria, and compressibility scaling — is in [Method: Design Space and Baseline Solution](PD-Method-Design-Space), including all equations, figures, and nomenclature.
