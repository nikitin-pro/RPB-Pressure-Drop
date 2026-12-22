# Cross-Validation

How each source model is checked against physical laws and against independent data, and how a champion is picked for every design point.

#### Stage 1 — Physical sanity checks

Within its claimed validity range, each model must produce physically feasible predictions — for a dry bed, a non-negative pressure drop — and must behave monotonically where physics expects it (pressure drop rising with velocity in both the viscous and inertial regimes). Points outside the claimed range are not judged; a non-finite prediction inside the range counts as a failure.

#### Stage 2 — Coverage and accuracy scores

Two per-model scores summarize reliability. **Coverage reliability** is the fraction of in-range points where the model stays physically feasible. **Experimental accuracy** measures how well the model reproduces independent experimental and CFD data, as a dataset-balanced weighted median of relative agreement. To avoid leakage, data the model was fitted on — and data from the same physical rigs — are excluded from its accuracy evaluation.

#### Stage 3 — Champion selection

For every design point the pipeline selects a champion: the model with the highest combined validity (physics × coverage × experimental accuracy) among those passing an absolute quality threshold. Ties break deterministically by physics validity, then breadth of input context, then publication year.

## What comes out

A per-model score table and a champion assignment over the whole design space, exported for inspection — see [Key Results](PD-Results).

---

> **Advanced version:** the full treatment — hard-constraint gateway, A-type rules, leakage-safe experimental support weighting, and the champion selection formula — is in [Method: Cross-Validation Framework](PD-Method-Cross-Validation), including all equations, figures, and nomenclature.
