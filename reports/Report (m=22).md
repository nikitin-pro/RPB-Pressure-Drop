# Refinement iteration m=22

## 1. Dataset Generation — Sobol m=22

- Sampled Sobol points: **4194304** ($m=22$, seed 20260928).
- Considered space $|\mathcal I|_\mathrm{cons}$ after $D,L,D_p$ manufacturability bounds: **685949** (16.4%).
- Bounds: $D=[0.05, 5.0]$ m, $L=[0.1, 10.0]$ m, $D_p=[2.0, 50.0]$ mm; sampled ratios remain $L/D$ and $D_p/D$.
- Reference gas: $\rho=1.177$ kg/m³, $\mu=1.823e-05$ Pa·s.
- Legacy-only arguments fixed to dry defaults: $\varepsilon_L=U_L=R_{L/G}=0$, water at 25 °C, $\sigma_p=0.055$ N/m. These are call compatibility defaults, not sampled dimensions.
- Predicted $\Delta P$ includes the isothermal compressible-flow correction; measured data are not corrected again.
- Registered/evaluated source models: **49**; unresolved: **0**.

| ID | Model | Finite points | Finite coverage | Claimed in-scope points | In-scope coverage | Status |
|---|---|---:|---:|---:|---:|---|
| model_001 | carman1937 | 68467 | 9.98% | 68467 | 9.98% | ok |
| model_002 | morcom1946 | 49190 | 7.17% | 49190 | 7.17% | ok |
| model_003 | leva1949 | 68132 | 9.93% | 68132 | 9.93% | ok |
| model_004 | rose1949 | 407493 | 59.41% | 407493 | 59.41% | ok |
| model_005 | ergun1952 | 56058 | 8.17% | 56058 | 8.17% | ok |
| model_006 | wentz1963 | 12433 | 1.81% | 12433 | 1.81% | ok |
| model_007 | kurten1966 | 64573 | 9.41% | 64573 | 9.41% | ok |
| model_008 | handly1968 | 131927 | 19.23% | 131927 | 19.23% | ok |
| model_009 | mehta1969 | 146 | 0.02% | 146 | 0.02% | ok |
| model_010 | hicks1970 | 37234 | 5.43% | 37234 | 5.43% | ok |
| model_011 | tallmadge1970 | 68607 | 10.00% | 68607 | 10.00% | ok |
| model_012 | reichelt1972 | 205370 | 29.94% | 205370 | 29.94% | ok |
| model_013 | kuo1978 | 9801 | 1.43% | 9801 | 1.43% | ok |
| model_014 | macdonald1979 | 521983 | 76.10% | 521983 | 76.10% | ok |
| model_015 | kta1981 | 10996 | 1.60% | 10996 | 1.60% | ok |
| model_016 | fahien1983 | 68607 | 10.00% | 68607 | 10.00% | ok |
| model_017 | foscolo1983 | 60528 | 8.82% | 60528 | 8.82% | ok |
| model_018 | jones1983 | 1052 | 0.15% | 1052 | 0.15% | ok |
| model_019 | meyer1985 | 585875 | 85.41% | 585875 | 85.41% | ok |
| model_020 | paterson1986 | 5309 | 0.77% | 5309 | 0.77% | ok |
| model_021 | comiti1989 | 23337 | 3.40% | 23337 | 3.40% | ok |
| model_022 | stichlmair1989 | 49265 | 7.18% | 60523 | 8.82% | ok |
| model_023 | watanabe1989 | 64573 | 9.41% | 64573 | 9.41% | ok |
| model_024 | fand1990 | 19419 | 2.83% | 19419 | 2.83% | ok |
| model_025 | foumeny1993 | 162 | 0.02% | 162 | 0.02% | ok |
| model_026 | lee1994 | 68607 | 10.00% | 68607 | 10.00% | ok |
| model_027 | liu1994 | 57832 | 8.43% | 57832 | 8.43% | ok |
| model_028 | hayes1995 | 10100 | 1.47% | 10100 | 1.47% | ok |
| model_029 | avontuur1996 | 65264 | 9.51% | 65264 | 9.51% | ok |
| model_030 | critoph1996 | 5951 | 0.87% | 5951 | 0.87% | ok |
| model_031 | oneill1997 | 67051 | 9.77% | 67051 | 9.77% | ok |
| model_032 | raichura1999 | 2645 | 0.39% | 2645 | 0.39% | ok |
| model_033 | eisfeld2001 | 274236 | 39.98% | 274236 | 39.98% | ok |
| model_034 | yu2002 | 501 | 0.07% | 501 | 0.07% | ok |
| model_035 | felice2004 | 3260 | 0.48% | 3260 | 0.48% | ok |
| model_036 | nemec2005 | 22087 | 3.22% | 22087 | 3.22% | ok |
| model_037 | montillet2007 | 6887 | 1.00% | 6887 | 1.00% | ok |
| model_038 | carpinlioglu2008 | 25623 | 3.74% | 25623 | 3.74% | ok |
| model_039 | ozahi2008 | 25057 | 3.65% | 25057 | 3.65% | ok |
| model_040 | cheng2011 | 66105 | 9.64% | 66105 | 9.64% | ok |
| model_041 | harrison2013 | 64323 | 9.38% | 64323 | 9.38% | ok |
| model_042 | erdim2015 | 3442 | 0.50% | 3442 | 0.50% | ok |
| model_043 | guo2017 | 132 | 0.02% | 132 | 0.02% | ok |
| model_044 | seckendorff2020 | 6439 | 0.94% | 6439 | 0.94% | ok |
| model_045 | cheng2021 | 4114 | 0.60% | 4114 | 0.60% | ok |
| model_046 | dixon2023 | 67051 | 9.77% | 67051 | 9.77% | ok |
| model_047 | reger2023 | 45026 | 6.56% | 45026 | 6.56% | ok |
| model_048 | wu2025 | 26242 | 3.83% | 26242 | 3.83% | ok |
| model_049 | xu2026 | 18557 | 2.71% | 18557 | 2.71% | ok |

*Finite points*: considered points with a numerical prediction. *Claimed in-scope points*: points where the model asserts validity, including non-finite predictions; this is the denominator used in §2.5. IDs are assigned by model year ascending.

### 2.8 Experimental Data Corpus

Loaded **8** datasets / **2339** points; global vote scale $\kappa$ computed from admissible training evidence. Only $\Delta P$ is required; wet composition/flow balances are absent.

| Facility | Dataset | Kind | N | v_complete | v_consistency | v_plot | v_instr | v_cfd | v_E | w_E |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| foumeny1993 | foumeny1993a | exp | 18 | 0.10 | 1.00 | 0.80 | 1.00 | 1.00 | 0.080 | 0.080 |
| foumeny1993 | foumeny1993b | exp | 54 | 0.10 | 1.00 | 0.80 | 0.50 | 1.00 | 0.040 | 0.040 |
| raichura1999 | raichura1999 | exp | 52 | 0.80 | 1.00 | 1.00 | 0.90 | 1.00 | 0.720 | 0.720 |
| carpinlioglu2008 | carpinlioglu2008 | exp | 48 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |
| cheng2011 | cheng2011 | exp | 45 | 0.70 | 1.00 | 1.00 | 0.50 | 1.00 | 0.350 | 0.350 |
| nikitin2026 | nikitin2026blower | exp | 225 | 1.00 | 1.00 | 1.00 | 0.80 | 1.00 | 0.800 | 0.800 |
| nikitin2026 | nikitin2026compressor | exp | 1790 | 1.00 | 1.00 | 1.00 | 0.80 | 1.00 | 0.800 | 0.800 |
| xu2026 | xu2026 | exp | 107 | 1.00 | 1.00 | 1.00 | 0.80 | 1.00 | 0.800 | 0.800 |

### 2.1 Hard Constraints

Only $\Delta P \ge -0.1$ Pa is enforced. Violating points are zeroed; absent predictions stay absent. 55 (model × point) values rejected.

| Model | Violations | In-scope points | Affected in-scope |
|---|---:|---:|---:|
| oneill1997 | 55 | 67051 | 0.082% |

### 2.2 A-type Rules

LST/TST applied only where model and rule contexts match exactly; 40 active points and 40 neighbors, asinh scaling + covariance whitening, distance/sensitivity/flatness/uniqueness gates, worst-rule combination.

Rule/model score arrays produced: **3820521**.

| Scope | Passed | Skipped (G2) | Skipped (G4) | Median $|\rho|$ | Flat-skips Σ | Flat-skips median |
|---|---:|---:|---:|---:|---:|---:|
| LST | 32 (65%) | 3 (6%) | 14 (29%) | 0.940 | 2709 | 53.500 |
| TST | 33 (67%) | 2 (4%) | 14 (29%) | 0.937 | 7384 | 179.500 |
| Global | 65 (66%) | 5 (5%) | 28 (29%) | 0.938 | 10093 | 100.000 |

#### Rule LST

| Model | Result | Median $|\rho|$ | Flat-skips |
|---|---|---:|---:|
| carman1937 | skipped (G4) | — | — |
| morcom1946 | passed | 0.965 | 20 (0.0%) |
| leva1949 | skipped (G2) | — | — |
| rose1949 | passed | 1.000 | 0 (0.0%) |
| ergun1952 | passed | 0.931 | 119 (0.3%) |
| wentz1963 | skipped (G2) | — | — |
| kurten1966 | passed | 0.915 | 15 (0.0%) |
| handly1968 | passed | 0.950 | 0 (0.0%) |
| mehta1969 | passed | 0.499 | 0 (0.0%) |
| hicks1970 | passed | 0.979 | 0 (0.0%) |
| tallmadge1970 | passed | 0.930 | 84 (0.2%) |
| reichelt1972 | skipped (G4) | — | — |
| kuo1978 | passed | 0.999 | 0 (0.0%) |
| macdonald1979 | passed | 0.932 | 645 (0.2%) |
| kta1981 | passed | 0.994 | 0 (0.0%) |
| fahien1983 | skipped (G4) | — | — |
| foscolo1983 | passed | 0.919 | 1076 (2.8%) |
| jones1983 | passed | 0.995 | 0 (0.0%) |
| meyer1985 | passed | 0.904 | 26 (0.0%) |
| paterson1986 | skipped (G4) | — | — |
| comiti1989 | skipped (G4) | — | — |
| stichlmair1989 | skipped (G4) | — | — |
| watanabe1989 | passed | 0.915 | 15 (0.0%) |
| fand1990 | skipped (G4) | — | — |
| foumeny1993 | passed | 0.943 | 98 (68.5%) |
| lee1994 | passed | 0.909 | 59 (0.1%) |
| liu1994 | skipped (G4) | — | — |
| hayes1995 | passed | 0.995 | 0 (0.0%) |
| avontuur1996 | passed | 0.933 | 183 (0.4%) |
| critoph1996 | passed | 0.996 | 0 (0.0%) |
| oneill1997 | skipped (G4) | — | — |
| raichura1999 | passed | 0.997 | 0 (0.0%) |
| eisfeld2001 | skipped (G4) | — | — |
| yu2002 | skipped (G2) | — | — |
| felice2004 | passed | 0.996 | 3 (0.1%) |
| nemec2005 | passed | 0.963 | 4 (0.0%) |
| montillet2007 | skipped (G4) | — | — |
| carpinlioglu2008 | passed | 0.977 | 0 (0.0%) |
| ozahi2008 | passed | 0.981 | 0 (0.0%) |
| cheng2011 | skipped (G4) | — | — |
| harrison2013 | skipped (G4) | — | — |
| erdim2015 | passed | 0.998 | 0 (0.0%) |
| guo2017 | passed | 0.790 | 48 (73.8%) |
| seckendorff2020 | passed | 0.988 | 0 (0.0%) |
| cheng2021 | passed | 0.987 | 0 (0.0%) |
| dixon2023 | skipped (G4) | — | — |
| reger2023 | passed | 0.960 | 26 (0.1%) |
| wu2025 | passed | 0.968 | 288 (1.8%) |
| xu2026 | passed | 0.993 | 0 (0.0%) |

#### Rule TST

| Model | Result | Median $|\rho|$ | Flat-skips |
|---|---|---:|---:|
| carman1937 | skipped (G4) | — | — |
| morcom1946 | passed | 0.966 | 102 (0.2%) |
| leva1949 | skipped (G2) | — | — |
| rose1949 | passed | 1.000 | 0 (0.0%) |
| ergun1952 | passed | 0.935 | 375 (0.7%) |
| wentz1963 | passed | 0.876 | 0 (0.0%) |
| kurten1966 | passed | 0.909 | 148 (0.2%) |
| handly1968 | passed | 0.927 | 0 (0.0%) |
| mehta1969 | skipped (G2) | — | — |
| hicks1970 | passed | 0.967 | 0 (0.0%) |
| tallmadge1970 | passed | 0.926 | 299 (0.4%) |
| reichelt1972 | skipped (G4) | — | — |
| kuo1978 | passed | 0.999 | 0 (0.0%) |
| macdonald1979 | passed | 0.932 | 3571 (0.7%) |
| kta1981 | passed | 0.993 | 0 (0.0%) |
| fahien1983 | skipped (G4) | — | — |
| foscolo1983 | passed | 0.911 | 1183 (2.0%) |
| jones1983 | passed | 0.993 | 0 (0.0%) |
| meyer1985 | passed | 0.905 | 491 (0.1%) |
| paterson1986 | skipped (G4) | — | — |
| comiti1989 | skipped (G4) | — | — |
| stichlmair1989 | skipped (G4) | — | — |
| watanabe1989 | passed | 0.909 | 148 (0.2%) |
| fand1990 | skipped (G4) | — | — |
| foumeny1993 | passed | 0.982 | 95 (58.6%) |
| lee1994 | passed | 0.898 | 211 (0.3%) |
| liu1994 | skipped (G4) | — | — |
| hayes1995 | passed | 0.996 | 0 (0.0%) |
| avontuur1996 | passed | 0.932 | 459 (0.7%) |
| critoph1996 | passed | 0.996 | 0 (0.0%) |
| oneill1997 | skipped (G4) | — | — |
| raichura1999 | passed | 0.997 | 0 (0.0%) |
| eisfeld2001 | skipped (G4) | — | — |
| yu2002 | passed | 0.998 | 0 (0.0%) |
| felice2004 | passed | 0.995 | 4 (0.1%) |
| nemec2005 | passed | 0.964 | 3 (0.0%) |
| montillet2007 | skipped (G4) | — | — |
| carpinlioglu2008 | passed | 0.953 | 0 (0.0%) |
| ozahi2008 | passed | 0.960 | 0 (0.0%) |
| cheng2011 | skipped (G4) | — | — |
| harrison2013 | skipped (G4) | — | — |
| erdim2015 | passed | 0.998 | 0 (0.0%) |
| guo2017 | passed | 0.886 | 22 (16.7%) |
| seckendorff2020 | passed | 0.987 | 0 (0.0%) |
| cheng2021 | passed | 0.992 | 0 (0.0%) |
| dixon2023 | skipped (G4) | — | — |
| reger2023 | passed | 0.955 | 9 (0.0%) |
| wu2025 | passed | 0.967 | 264 (1.0%) |
| xu2026 | passed | 0.993 | 0 (0.0%) |

`Median |ρ|` — local monotonicity: Spearman rank correlation between the rule input and the model output over the 40 nearest neighbors of each point (asinh-scaled, whitened context space). A rule is applied to a model only if its sensitivity exceeds the noise floor $\theta=0.128$ (expected $|\rho|$ under independence); points with $|\rho|$ above the noise floor but in the wrong direction are penalized, weak positive trends are not. `Flat-skips` — positions exempted from scoring because the local output variation lies below the $\Delta P$ noise floor (no usable $\rho$ evidence); they are treated as neutral, not a penalty. Flat-skips medians are calculated among non-zero values only; flat-skip percentages are relative to the in-range scored positions of the same rule-model pair. skipped (G2): insufficient in-range samples or failed global gates; skipped (G4): model context does not match the rule context; failed (G1): non-finite context features. A model affected by several rules takes the worst rule score.

### 2.5 Global Model Scores

Coverage: fraction of in-scope considered points with $v_\mathrm{phys}\ge\tau$; in-scope non-finite predictions fail. Experimental accuracy: dataset-balanced weighted median of $1-|y-\hat y|/\max(|y|,5\,\mathrm{Pa})$ over independent in-scope corpus rows; non-finite predictions score 0. Models without scored evidence take $v_\mathrm{exp}^{(m)}=0.500$: the fallback value, since experimental data occupy 3.3% of the design space (share of $3^6$ equal-population cells over the considered design space holding at least one data row), below the 20% threshold.

| Model | Design points in scope | Failed points in scope | $v_\mathrm{cov}$ | Exp/CFD points in scope | $v_\mathrm{exp}^{(m)}$ |
|---|---:|---:|---:|---:|---:|
| carman1937 | 68467 | 0 | 1.000 | 2107 | 0.556 |
| morcom1946 | 49190 | 0 | 1.000 | 1336 | 0.547 |
| leva1949 | 68132 | 0 | 1.000 | 2121 | 0.000 |
| rose1949 | 407493 | 0 | 1.000 | 1798 | -42.914 |
| ergun1952 | 56058 | 0 | 1.000 | 177 | 0.792 |
| wentz1963 | 12433 | 0 | 1.000 | 0 | 0.500 |
| kurten1966 | 64573 | 0 | 1.000 | 2066 | 0.531 |
| handly1968 | 131927 | 0 | 1.000 | 1190 | 0.586 |
| mehta1969 | 146 | 0 | 1.000 | 0 | 0.500 |
| hicks1970 | 37234 | 0 | 1.000 | 1227 | -4692.347 |
| tallmadge1970 | 68607 | 0 | 1.000 | 2148 | 0.477 |
| reichelt1972 | 205370 | 0 | 1.000 | 2121 | 0.478 |
| kuo1978 | 9801 | 0 | 1.000 | 8 | 0.456 |
| macdonald1979 | 521983 | 0 | 1.000 | 2207 | 0.341 |
| kta1981 | 10996 | 0 | 1.000 | 423 | 0.878 |
| fahien1983 | 68607 | 0 | 1.000 | 2148 | 0.484 |
| foscolo1983 | 60528 | 0 | 1.000 | 1376 | 0.407 |
| jones1983 | 1052 | 0 | 1.000 | 1 | 0.921 |
| meyer1985 | 585875 | 0 | 1.000 | 2201 | 0.410 |
| paterson1986 | 5309 | 0 | 1.000 | 1781 | 0.490 |
| comiti1989 | 23337 | 0 | 1.000 | 345 | -5.128 |
| stichlmair1989 | 60523 | 11258 | 0.814 | 0 | 0.500 |
| watanabe1989 | 64573 | 0 | 1.000 | 2066 | 0.531 |
| fand1990 | 19419 | 0 | 1.000 | 165 | 0.352 |
| foumeny1993 | 162 | 0 | 1.000 | 0 | 0.500 |
| lee1994 | 68607 | 0 | 1.000 | 2148 | 0.271 |
| liu1994 | 57832 | 0 | 1.000 | 1951 | 0.004 |
| hayes1995 | 10100 | 0 | 1.000 | 1269 | -49.423 |
| avontuur1996 | 65264 | 0 | 1.000 | 2055 | 0.581 |
| critoph1996 | 5951 | 0 | 1.000 | 0 | 0.500 |
| oneill1997 | 67051 | 55 | 0.999 | 1390 | 0.682 |
| raichura1999 | 2645 | 0 | 1.000 | 1191 | -3.262 |
| eisfeld2001 | 274236 | 0 | 1.000 | 2151 | 0.547 |
| yu2002 | 501 | 0 | 1.000 | 0 | 0.500 |
| felice2004 | 3260 | 0 | 1.000 | 89 | 0.364 |
| nemec2005 | 22087 | 0 | 1.000 | 653 | -0.407 |
| montillet2007 | 6887 | 0 | 1.000 | 254 | 0.227 |
| carpinlioglu2008 | 25623 | 0 | 1.000 | 9 | 0.679 |
| ozahi2008 | 25057 | 0 | 1.000 | 52 | 0.640 |
| cheng2011 | 66105 | 0 | 1.000 | 2096 | 0.564 |
| harrison2013 | 64323 | 0 | 1.000 | 797 | 0.884 |
| erdim2015 | 3442 | 0 | 1.000 | 12 | 0.473 |
| guo2017 | 132 | 0 | 1.000 | 41 | -4.765 |
| seckendorff2020 | 6439 | 0 | 1.000 | 0 | 0.500 |
| cheng2021 | 4114 | 0 | 1.000 | 45 | 0.973 |
| dixon2023 | 67051 | 0 | 1.000 | 1999 | 0.538 |
| reger2023 | 45026 | 0 | 1.000 | 1664 | 0.495 |
| wu2025 | 26242 | 0 | 1.000 | 1888 | 0.210 |
| xu2026 | 18557 | 0 | 1.000 | 0 | 0.500 |

Champion–data agreement per dataset, $q=\operatorname*{median}_{e\in\mathcal{E}_{dm}}\!\left(1-\frac{|y_e-\hat y_e|}{\max(|y_e|,5\,\mathrm{Pa})}\right)$, where $\mathcal{E}_{dm}$ are the leakage-admitted in-scope points of dataset $d$ for model $m$ (datasets of one facility are reported separately, e.g. the nikitin2026 blower and compressor runs). One failed dataset is a single vote in the dataset-balanced $v_\mathrm{exp}^{(m)}$ and may stay hidden there; this table exposes it. "—" marks datasets with no in-scope points; "excl." marks datasets where the model is in scope but the dataset is its own fit source (leakage-excluded).

| Champion | foumeny1993a | foumeny1993b | raichura1999 | carpinlioglu2008 | cheng2011 | nikitin2026blower | nikitin2026compressor | xu2026 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| eisfeld2001 | 0.808 | 0.854 | 0.901 | 0.677 | -0.049 | 0.542 | -0.844 | 0.203 |
| handly1968 | 0.942 | 0.922 | 0.947 | 0.602 | 0.346 | 0.532 | -2.802 | 0.166 |
| harrison2013 | 0.866 | 0.890 | 0.947 | — | — | — | -0.475 | — |
| carpinlioglu2008 | — | — | 0.679 | excl. | — | — | — | — |
| xu2026 | — | — | — | — | — | — | — | excl. |
| cheng2021 | — | — | — | — | 0.973 | — | — | — |
| critoph1996 | — | — | — | — | — | — | — | — |
| oneill1997 | 0.825 | 0.870 | 0.826 | 0.672 | — | 0.621 | -0.861 | — |
| jones1983 | — | 0.921 | — | — | — | — | — | — |
| avontuur1996 | 0.785 | 0.851 | 0.882 | 0.595 | — | 0.535 | -0.637 | — |
| kta1981 | 0.944 | 0.946 | 0.932 | — | — | — | -3.719 | — |
| carman1937 | 0.755 | 0.841 | 0.899 | 0.594 | — | 0.518 | -0.616 | — |

### 2.9 Champion Selection

Highest $S_i=v_{\mathrm{phys},i}v_{\mathrm{cov}}^{(m)}v_{\mathrm{exp}}^{(m)}$ wins among $S_i\ge0.5$. Exact score ties break by $v_{\mathrm{phys},i}$, then context size, then year descending.

**12** champions selected; **309712/685949** considered points have a champion (45.2%).

| Champion | Points | Share of covered |
|---|---:|---:|
| eisfeld2001 | 106798 | 34.5% |
| handly1968 | 89388 | 28.9% |
| harrison2013 | 63297 | 20.4% |
| carpinlioglu2008 | 22790 | 7.4% |
| xu2026 | 15375 | 5.0% |
| cheng2021 | 4114 | 1.3% |
| critoph1996 | 3582 | 1.2% |
| oneill1997 | 2335 | 0.8% |
| *Other champions with shares <0.5%* | 2033 | 0.7% |

![Validity distribution](report_images/validity_histogram.png)

Coverage per input parameter over the considered design space. Bars are equal-count deciles, so their widths reflect the sampling density: log-scaled parameters ($L$, $D_p$, $U_s$) produce narrow bars bunched at the low end and a wide upper-tail bar under linear axes; duplicate quantile edges (parameter plateaus) are merged into wider bars.

![Coverage profiles](report_images/coverage_profiles.png)

## 3. Gap Detection

Blind iff champion ΔP is absent or final validity $S_i<0.5$. Considered points: 685949; blind: 376237 (54.8%).

### 3.1 Blind-Spot Rules

| Size   | Confidence   | Blind Spot Ranges                                                                               | Absolute Envelope                                             |
|:-------|:-------------|:------------------------------------------------------------------------------------------------|:--------------------------------------------------------------|
| 16.7%  | 94.2%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.412$ AND $\varepsilon ≤ 0.507$                              | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 14.1%  | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.4$ AND $U_s ≤ 0.0526$                                       | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 10.6%  | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.64$                                                         | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 9.7%   | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.4$ AND $\varepsilon ≤ 0.57$ AND $U_s ≤ 0.0738$              | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 9.4%   | 99.9%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.4$ AND $\varepsilon ≤ 0.52$ AND $U_s ≤ 0.158$               | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 9.1%   | 75.5%        | $\phi_s > 0.578$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.57$ AND $\varepsilon ≤ 0.64$           | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 7.4%   | 99.5%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.57$ AND $U_s ≤ 0.0738$                                      | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 5.6%   | 95.7%        | $\phi_s ≤ 0.69$ AND $\varepsilon > 0.52$ AND $\varepsilon ≤ 0.57$                               | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 5.5%   | 95.7%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.57$ AND $\varepsilon ≤ 0.64$ AND $U_s ≤ 0.158$              | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 5.1%   | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.56$ AND $L/D ≤ 1.46$                                        | L ∈ [0.10, 7.26] m; D ∈ [0.07, 5.00] m; D_p ∈ [2.0, 50.0] mm  |
| 4.7%   | 87.7%        | $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.4$ AND $U_s ≤ 0.65$                                         | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 4.7%   | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.64$ AND $U_s ≤ 0.158$                                       | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 3.9%   | 99.3%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.52$ AND $\varepsilon ≤ 0.57$ AND $U_s ≤ 0.158$              | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 3.4%   | 88.5%        | $\phi_s > 0.575$ AND $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.56$ AND $U_s ≤ 0.492$ AND $L/D ≤ 1.46$ | L ∈ [0.10, 7.25] m; D ∈ [0.07, 5.00] m; D_p ∈ [2.0, 50.0] mm  |
| 3.2%   | 84.1%        | $\phi_s > 0.69$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.52$ AND $\varepsilon ≤ 0.57$            | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 3.2%   | 100.0%       | $\phi_s ≤ 0.578$ AND $\varepsilon > 0.57$ AND $\varepsilon ≤ 0.64$                              | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 3.1%   | 92.4%        | $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.4$ AND $U_s ≤ 0.158$                                        | L ∈ [0.10, 9.99] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm  |
| 2.3%   | 85.2%        | $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.4$ AND $U_s > 0.65$                                         | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 2.3%   | 94.0%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.507$ AND $\varepsilon ≤ 0.52$                               | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 2.3%   | 94.1%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.4$ AND $\varepsilon ≤ 0.412$                                | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 1.8%   | 88.9%        | $\phi_s ≤ 0.575$ AND $\varepsilon ≤ 0.56$ AND $L/D ≤ 1.46$                                      | L ∈ [0.10, 7.21] m; D ∈ [0.07, 5.00] m; D_p ∈ [2.0, 50.0] mm  |

**Refinement stop at m=22**: 2 consecutive structurally stable increments; blind-rate CI halfwidth 0.118pp. all stability criteria passed.

## Refinement history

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

