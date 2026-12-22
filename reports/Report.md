# Dry Packed-Bed Pressure-Drop Cross-Validation Report

Run started 2026-12-20 18:50:00. Refinement=on.

**m=6 refinement continues**: first level; blind CI halfwidth 34.355pp>0.444444pp.

- **m=6** — considered points: 9, blind: 4 (44.44%), not stable.
**m=7 refinement continues**: champion TV 0.088>0.02; blind Δ0.0760; blind CI halfwidth 24.800pp>0.368421pp.

- **m=7** — considered points: 19, blind: 7 (36.84%), not stable.
**m=8 refinement continues**: champion TV 0.196>0.02; blind Δ0.1444; blind CI halfwidth 16.300pp>0.512821pp.

- **m=8** — considered points: 39, blind: 20 (51.28%), not stable.
**m=9 refinement continues**: champion TV 0.076>0.02; blind Δ0.0593; blind CI halfwidth 11.102pp>0.453488pp.

- **m=9** — considered points: 86, blind: 39 (45.35%), not stable.
**m=10 refinement continues**: champion TV 0.117>0.02; blind Δ0.0854; blind-region Jaccard 0.85; blind CI halfwidth 7.730pp>0.538922pp.

- **m=10** — considered points: 167, blind: 90 (53.89%), not stable.
**m=11 refinement continues**: champion TV 0.028>0.02; A-rule Δ33.11pp; blind Δ0.0063; blind CI halfwidth 5.446pp>0.545181pp.

- **m=11** — considered points: 332, blind: 181 (54.52%), not stable.
**m=12 refinement continues**: champion TV 0.025>0.02; A-rule Δ0.44pp; blind Δ0.0033; blind CI halfwidth 3.811pp>0.548435pp.

- **m=12** — considered points: 671, blind: 368 (54.84%), not stable.
**m=13 refinement continues**: A-rule Δ30.93pp; blind Δ0.0054; blind CI halfwidth 2.696pp>0.543007pp.

- **m=13** — considered points: 1337, blind: 726 (54.30%), not stable.
**m=14 refinement continues**: A-rule Δ1.31pp; blind CI halfwidth 1.900pp>0.543519pp.

- **m=14** — considered points: 2677, blind: 1455 (54.35%), not stable.
**m=15 refinement continues**: A-rule Δ5.66pp; blind Δ0.0042; blind CI halfwidth 1.338pp>0.547672pp.

- **m=15** — considered points: 5370, blind: 2941 (54.77%), not stable.
**m=16 refinement continues**: A-rule Δ6.91pp; blind CI halfwidth 0.946pp>0.548297pp.

- **m=16** — considered points: 10715, blind: 5875 (54.83%), not stable.
**m=17 refinement continues**: A-rule Δ1.43pp; blind CI halfwidth 0.668pp>0.548182pp.

- **m=17** — considered points: 21429, blind: 11747 (54.82%), not stable.
**m=18 refinement continues**: A-rule Δ0.21pp.

- **m=18** — considered points: 42874, blind: 23527 (54.87%), not stable.
**m=19 refinement continues**: A-rule Δ0.20pp.

- **m=19** — considered points: 85737, blind: 46967 (54.78%), not stable.
**m=20 refinement continues**: A-rule Δ0.31pp.

- **m=20** — considered points: 171459, blind: 93967 (54.80%), not stable.
**m=21 refinement continues**: all stability criteria passed.

- **m=21** — considered points: 342942, blind: 188089 (54.85%), stable.
**Refinement stop at m=22**: 2 consecutive structurally stable increments; blind-rate CI halfwidth 0.118pp. all stability criteria passed.

- **m=22** — considered points: 685949, blind: 376237 (54.85%), stable.

## Sobol Refinement History

Each row uses the cumulative considered population. Drift columns compare identical previous-prefix rows; TV includes the blind class.

| m | I_cons | Blind points | Blind rate (95% upper) | Models skipped A-rules | A-rules coverage | Champions coverage stabilization (→0) | ΔP median drift | Validity drift | Champion drift | Blind Jaccard | Gap rules | Decision |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 6 | 9 | 4 (—) | 44.444% (78.80%) | 49/49 | 0.0% | — | — | — | — | — | 1 | refine |
| 7 | 19 | 7 (+3) | 36.842% (61.64%) | 49/49 | 0.0% (+0.0%) | 0.088 | 0.000 | 0.000 | 0.0% | 1.00 | 1 | refine |
| 8 | 39 | 20 (+13) | 51.282% (67.58%) | 49/49 | 0.0% (+0.0%) | 0.196 | 0.000 | 0.000 | 0.0% | 1.00 | 1 | refine |
| 9 | 86 | 39 (+19) | 45.349% (56.45%) | 46/49 | 0.0% (+0.0%) | 0.076 | 0.000 | 0.000 | 0.0% | 1.00 | 1 | refine |
| 10 | 167 | 90 (+44) | 53.892% (61.62%) | 46/49 | 0.0% (+0.0%) | 0.117 | 0.000 | 0.000 | 8.1% | 0.85 | 3 | refine |
| 11 | 332 | 181 (+91) | 54.518% (59.96%) | 45/49 | 33.1% (+33.1%) | 0.028 | 0.000 | 0.000 | 0.0% | 1.00 | 6 | refine |
| 12 | 671 | 368 (+187) | 54.844% (58.65%) | 37/49 | 32.7% (+0.4%) | 0.025 | 0.000 | 0.000 | 0.0% | 1.00 | 9 | refine |
| 13 | 1337 | 726 (+358) | 54.301% (57.00%) | 30/49 | 43.2% (+30.9%) | 0.016 | 0.000 | 0.000 | 0.0% | 1.00 | 15 | refine |
| 14 | 2677 | 1455 (+729) | 54.352% (56.25%) | 27/49 | 42.1% (+1.3%) | 0.008 | 0.000 | 0.000 | 0.0% | 1.00 | 19 | refine |
| 15 | 5370 | 2941 (+1486) | 54.767% (56.10%) | 24/49 | 42.8% (+5.7%) | 0.006 | 0.000 | 0.000 | 0.0% | 1.00 | 15 | refine |
| 16 | 10715 | 5875 (+2934) | 54.830% (55.78%) | 20/49 | 44.0% (+6.9%) | 0.004 | 0.000 | 0.000 | 0.0% | 1.00 | 20 | refine |
| 17 | 21429 | 11747 (+5872) | 54.818% (55.49%) | 20/49 | 43.9% (+1.4%) | 0.002 | 0.000 | 0.000 | 0.0% | 1.00 | 16 | refine |
| 18 | 42874 | 23527 (+11780) | 54.875% (55.35%) | 19/49 | 44.2% (+0.2%) | 0.002 | 0.000 | 0.000 | 0.0% | 1.00 | 20 | refine |
| 19 | 85737 | 46967 (+23440) | 54.780% (55.11%) | 18/49 | 44.3% (+0.2%) | 0.001 | 0.000 | 0.000 | 0.0% | 1.00 | 21 | refine |
| 20 | 171459 | 93967 (+47000) | 54.804% (55.04%) | 17/49 | 44.3% (+0.3%) | 0.001 | 0.000 | 0.000 | 0.0% | 1.00 | 20 | refine |
| 21 | 342942 | 188089 (+94122) | 54.846% (55.01%) | 15/49 | 44.3% (+0.0%) | 0.001 | 0.000 | 0.000 | 0.0% | 1.00 | 20 | stable |
| 22 | 685949 | 376237 (+188148) | 54.849% (54.97%) | 15/49 | 44.3% (+0.0%) | 0.000 | 0.000 | 0.000 | 0.0% | 1.00 | 21 | stop |

**Columns**: `m` — Sobol level (2^m sampled points); `I_cons` — cumulative considered points after manufacturability bounds; `Blind points` — cumulative blind points, with the points added by this increment in parentheses; `Blind rate (95% upper)` — blind share of I_cons and its one-sided 95% upper confidence bound; `Models skipped A-rules` — models without applicable A-rule scores (total evaluated minus models eligible under LST or TST); these compete for champion at neutral, unmodified validity; `A-rules coverage` — share of champion-covered points whose champion passed an A-rule (larger of the LST/TST values), with the change vs. the previous prefix in parentheses; `Champions coverage stabilization (→0)` — total-variation distance of champion-share distributions between prefixes, tending to 0 as champion composition stabilizes; `ΔP median drift` — median relative ΔP change on points shared with the previous prefix; `Validity drift` — 90th-percentile absolute validity change on shared points; `Champion drift` — share of shared points whose champion model changed (0% means no flips); `Blind Jaccard` — overlap of blind-point sets between prefixes; `Gap rules` — localized blind-spot rules that survived detection; `Decision` — refinement control (refine / stable / stop).
Detailed machine-readable history: [CSV](refinement_history.csv) · [JSON](refinement_history.json).

## 4. NN Surrogate

### 4.1 Baseline NN

Single-output weighted-Huber surrogate of champion $\Delta P$. Errors use $|\hat y-y|/\max(|y|,5\,\mathrm{Pa})$; 8:2 train/validation design-point split, shared with the validity NN; not facility holdouts.

| Split | n | MARE | median rel. | median gain vs train |
|---|---:|---:|---:|---:|
| train | 247620 | 0.036 | 0.021 | +0.0% |
| val | 62092 | 0.037 | 0.021 | +1.1% |

Optimization: **625 epochs**, best validation Huber=0.00020093, stopped by **patience** (patience=60).

### 4.2 Experimental residual NN

Global + facility-specific residual trained on experimental points; facility embeddings are excluded from production export.

Optimization: **75 epochs**, best val facility Huber=0.56182, stopped by **patience** (patience=60). Exported refit: 500 epochs on all leakage-admitted points, no early stopping.

| Split | Facilities | N | Baseline MARE | Composite MARE | Composite median rel |
|---|---:|---:|---:|---:|---:|
| train | 4 | 2187 | 2.074 | 1.726 | 1.250 |
| validation | 1 | 107 | 0.607 | 0.605 | 0.468 |
| test | 1 | 45 | 0.211 | 0.210 | 0.131 |

Train/validation/test here are facility groups where available. Metrics on training facilities are fit diagnostics. Full train-only global-score recomputation for held-out facility evaluation is not implemented.


Correction on valid design points, |composite − baseline| / max(|baseline|, 5 Pa):

| Share of valid points corrected by more than | 5% | 20% | 50% | median |
|---|---:|---:|---:|---:|
| | 40.2% | 22.7% | 10.3% | 1.9% |

Median deviation of the exported composite from the experimental data, per source (bar color = facility split):

| Source | n | Split | Median deviation |
|---|---:|---|---:|
| xu2026 | 107 | validation | 47.4% |
| nikitin2026blower | 225 | train | 42.1% |
| foumeny1993a | 18 | train | 41.8% |
| raichura1999 | 52 | train | 25.4% |
| nikitin2026compressor | 1790 | train | 21.7% |
| foumeny1993b | 54 | train | 18.6% |
| carpinlioglu2008 | 48 | train | 17.5% |
| cheng2011 | 45 | test | 10.4% |

![Composite deviation by source](report_images/composite_deviation_by_source.png)

### 4.4 Validity NN

Targets are soft validity scores around $\tau=0.5$; blind points target zero. The fractional field $p\in[0,1]$ is the primary output of the network; `base_mae`/`base_brier` are the zero-predictor baselines. The served boolean gate ($p>0.5$) is diagnosed separately in §4.6.

| Split | n | MAE | base_mae | Brier | base_brier |
|---|---:|---:|---:|---:|---:|
| train | 548760 | 0.3389 | 0.3706 | 0.1502 | 0.3124 |
| val | 137189 | 0.3386 | 0.3718 | 0.1500 | 0.3134 |
**Columns**: `MAE` — mean $|p-p^\text{target}|$ over the split's design points, the fractional-validity error; `base_mae` — mean $p^\text{target}$ of the zero predictor (predicting $p=0$ everywhere); `Brier` — mean squared error against the soft target; `base_brier` — the same for the zero predictor. Lower is better for all columns.

Each predicted point carries a binary flag `valid = in-box & (p > 0.6)`. "Valid" means: the point lies inside the considered design envelope, and the validity network — with 99.9% precision — locates it within the region where a champion correlation exists and passed cross-validation (44.4% of the space at threshold $p \ge 0.6$, vs 45.2% true champion coverage). "Invalid" means the point is outside that region or outside the envelope. The flag certifies the provenance of the prediction, not its accuracy.


Optimization: 708 epochs, stopped by patience.

### 4.6 Production diagnostics

Exported and reloaded `models/production_composite.pt2` (torch.export); batch-1 vs batch-N max relative difference 0.

| Hard check | Result | Detail |
|---|---|---|
| finite whole-space forward | PASS | range [0, 3.03e+06] Pa |
| p in [0,1] | PASS | min/max 0.188/0.88 |
| out-of-box gate | PASS | D=1e6 m → invalid |
| served gate (p>0.6) vs champion labels | info | flag opens 304861/685949 considered points (44.4); precision 0.999, recall 0.983 (champion share 45.2%) |
| gated ΔP nonnegative | PASS | n=304861, range [0.0, 587909.5] |

GBM 5-fold out-of-fold floor: median rel=0.134. NN val median rel=0.021; ratio=0.15 (alarm >1.5, fail >2.5; advisory). NN/floor comparison uses **val**, not in-sample train error.


## Completion

Total wall time: 1090.9 s.

## Resource Usage — Peak

| Stage | Wall time (s) | Peak process-tree RSS (GiB) |
|---|---:|---:|
| m=6: model evaluation | 0.36 | 0.129 |
| m=6: experimental data | 0.05 | 0.193 |
| m=6: cross-validation + A/HC/global scores | 0.28 | 0.195 |
| m=6: gap detection | 0.02 | 0.223 |
| m=7: model evaluation | 0.03 | 0.225 |
| m=7: experimental data | 0.04 | 0.225 |
| m=7: cross-validation + A/HC/global scores | 0.22 | 0.226 |
| m=7: gap detection | 0.01 | 0.240 |
| m=8: model evaluation | 0.03 | 0.240 |
| m=8: experimental data | 0.04 | 0.240 |
| m=8: cross-validation + A/HC/global scores | 0.21 | 0.241 |
| m=8: gap detection | 0.01 | 0.257 |
| m=9: model evaluation | 0.03 | 0.257 |
| m=9: experimental data | 0.04 | 0.257 |
| m=9: cross-validation + A/HC/global scores | 0.22 | 0.257 |
| m=9: gap detection | 0.01 | 0.280 |
| m=10: model evaluation | 0.03 | 0.280 |
| m=10: experimental data | 0.04 | 0.281 |
| m=10: cross-validation + A/HC/global scores | 0.26 | 0.282 |
| m=10: gap detection | 0.01 | 0.295 |
| m=11: model evaluation | 0.03 | 0.295 |
| m=11: experimental data | 0.04 | 0.296 |
| m=11: cross-validation + A/HC/global scores | 0.24 | 0.296 |
| m=11: gap detection | 0.01 | 0.310 |
| m=12: model evaluation | 0.04 | 0.310 |
| m=12: experimental data | 0.04 | 0.313 |
| m=12: cross-validation + A/HC/global scores | 0.29 | 0.313 |
| m=12: gap detection | 0.01 | 0.319 |
| m=13: model evaluation | 0.05 | 0.319 |
| m=13: experimental data | 0.04 | 0.320 |
| m=13: cross-validation + A/HC/global scores | 0.37 | 0.320 |
| m=13: gap detection | 0.01 | 0.345 |
| m=14: model evaluation | 0.06 | 0.345 |
| m=14: experimental data | 0.04 | 0.351 |
| m=14: cross-validation + A/HC/global scores | 0.53 | 0.410 |
| m=14: gap detection | 0.02 | 0.410 |
| m=15: model evaluation | 0.10 | 0.410 |
| m=15: experimental data | 0.04 | 0.445 |
| m=15: cross-validation + A/HC/global scores | 0.86 | 0.517 |
| m=15: gap detection | 0.02 | 0.524 |
| m=16: model evaluation | 0.17 | 0.524 |
| m=16: experimental data | 0.04 | 0.586 |
| m=16: cross-validation + A/HC/global scores | 1.59 | 0.736 |
| m=16: gap detection | 0.03 | 0.737 |
| m=17: model evaluation | 0.34 | 0.737 |
| m=17: experimental data | 0.04 | 0.862 |
| m=17: cross-validation + A/HC/global scores | 2.93 | 1.085 |
| m=17: gap detection | 0.04 | 1.085 |
| m=18: model evaluation | 0.63 | 1.217 |
| m=18: experimental data | 0.04 | 1.341 |
| m=18: cross-validation + A/HC/global scores | 5.71 | 1.757 |
| m=18: gap detection | 0.08 | 1.686 |
| m=19: model evaluation | 1.24 | 1.982 |
| m=19: experimental data | 0.04 | 1.466 |
| m=19: cross-validation + A/HC/global scores | 11.61 | 2.776 |
| m=19: gap detection | 0.14 | 2.776 |
| m=20: model evaluation | 2.59 | 3.715 |
| m=20: experimental data | 0.04 | 2.835 |
| m=20: cross-validation + A/HC/global scores | 23.87 | 5.074 |
| m=20: gap detection | 0.29 | 3.419 |
| m=21: model evaluation | 5.15 | 5.256 |
| m=21: experimental data | 0.04 | 4.461 |
| m=21: cross-validation + A/HC/global scores | 49.38 | 7.621 |
| m=21: gap detection | 0.61 | 7.610 |
| m=22: model evaluation | 10.54 | 8.356 |
| m=22: experimental data | 0.04 | 6.828 |
| m=22: cross-validation + A/HC/global scores | 103.58 | 9.659 |
| m=22: gap detection | 1.38 | 8.833 |
| m=22: NN training/export/diagnostics | 862.55 | 7.820 |

