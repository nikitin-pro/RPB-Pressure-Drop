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