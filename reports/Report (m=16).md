# Refinement iteration m=16

## 1. Dataset Generation — Sobol m=16

- Sampled Sobol points: **65536** ($m=16$, seed 20260928).
- Considered space $|\mathcal I|_\mathrm{cons}$ after $D,L,D_p$ manufacturability bounds: **10715** (16.3%).
- Bounds: $D=[0.05, 5.0]$ m, $L=[0.1, 10.0]$ m, $D_p=[2.0, 50.0]$ mm; sampled ratios remain $L/D$ and $D_p/D$.
- Reference gas: $\rho=1.177$ kg/m³, $\mu=1.823e-05$ Pa·s.
- Legacy-only arguments fixed to dry defaults: $\varepsilon_L=U_L=R_{L/G}=0$, water at 25 °C, $\sigma_p=0.055$ N/m. These are call compatibility defaults, not sampled dimensions.
- Predicted $\Delta P$ includes the isothermal compressible-flow correction; measured data are not corrected again.
- Registered/evaluated source models: **49**; unresolved: **0**.

| ID | Model | Finite points | Finite coverage | Claimed in-scope points | In-scope coverage | Status |
|---|---|---:|---:|---:|---:|---|
| model_001 | carman1937 | 1068 | 9.97% | 1068 | 9.97% | ok |
| model_002 | morcom1946 | 768 | 7.17% | 768 | 7.17% | ok |
| model_003 | leva1949 | 1060 | 9.89% | 1060 | 9.89% | ok |
| model_004 | rose1949 | 6363 | 59.38% | 6363 | 59.38% | ok |
| model_005 | ergun1952 | 868 | 8.10% | 868 | 8.10% | ok |
| model_006 | wentz1963 | 190 | 1.77% | 190 | 1.77% | ok |
| model_007 | kurten1966 | 1003 | 9.36% | 1003 | 9.36% | ok |
| model_008 | handly1968 | 2059 | 19.22% | 2059 | 19.22% | ok |
| model_009 | mehta1969 | 1 | 0.01% | 1 | 0.01% | ok |
| model_010 | hicks1970 | 584 | 5.45% | 584 | 5.45% | ok |
| model_011 | tallmadge1970 | 1070 | 9.99% | 1070 | 9.99% | ok |
| model_012 | reichelt1972 | 3201 | 29.87% | 3201 | 29.87% | ok |
| model_013 | kuo1978 | 154 | 1.44% | 154 | 1.44% | ok |
| model_014 | macdonald1979 | 8127 | 75.85% | 8127 | 75.85% | ok |
| model_015 | kta1981 | 167 | 1.56% | 167 | 1.56% | ok |
| model_016 | fahien1983 | 1070 | 9.99% | 1070 | 9.99% | ok |
| model_017 | foscolo1983 | 944 | 8.81% | 944 | 8.81% | ok |
| model_018 | jones1983 | 15 | 0.14% | 15 | 0.14% | ok |
| model_019 | meyer1985 | 9113 | 85.05% | 9113 | 85.05% | ok |
| model_020 | paterson1986 | 85 | 0.79% | 85 | 0.79% | ok |
| model_021 | comiti1989 | 360 | 3.36% | 360 | 3.36% | ok |
| model_022 | stichlmair1989 | 781 | 7.29% | 951 | 8.88% | ok |
| model_023 | watanabe1989 | 1003 | 9.36% | 1003 | 9.36% | ok |
| model_024 | fand1990 | 306 | 2.86% | 306 | 2.86% | ok |
| model_025 | foumeny1993 | 3 | 0.03% | 3 | 0.03% | ok |
| model_026 | lee1994 | 1070 | 9.99% | 1070 | 9.99% | ok |
| model_027 | liu1994 | 904 | 8.44% | 904 | 8.44% | ok |
| model_028 | hayes1995 | 160 | 1.49% | 160 | 1.49% | ok |
| model_029 | avontuur1996 | 1015 | 9.47% | 1015 | 9.47% | ok |
| model_030 | critoph1996 | 101 | 0.94% | 101 | 0.94% | ok |
| model_031 | oneill1997 | 1046 | 9.76% | 1046 | 9.76% | ok |
| model_032 | raichura1999 | 42 | 0.39% | 42 | 0.39% | ok |
| model_033 | eisfeld2001 | 4280 | 39.94% | 4280 | 39.94% | ok |
| model_034 | yu2002 | 7 | 0.07% | 7 | 0.07% | ok |
| model_035 | felice2004 | 52 | 0.49% | 52 | 0.49% | ok |
| model_036 | nemec2005 | 351 | 3.28% | 351 | 3.28% | ok |
| model_037 | montillet2007 | 115 | 1.07% | 115 | 1.07% | ok |
| model_038 | carpinlioglu2008 | 395 | 3.69% | 395 | 3.69% | ok |
| model_039 | ozahi2008 | 388 | 3.62% | 388 | 3.62% | ok |
| model_040 | cheng2011 | 1025 | 9.57% | 1025 | 9.57% | ok |
| model_041 | harrison2013 | 1001 | 9.34% | 1001 | 9.34% | ok |
| model_042 | erdim2015 | 60 | 0.56% | 60 | 0.56% | ok |
| model_043 | guo2017 | 2 | 0.02% | 2 | 0.02% | ok |
| model_044 | seckendorff2020 | 103 | 0.96% | 103 | 0.96% | ok |
| model_045 | cheng2021 | 71 | 0.66% | 71 | 0.66% | ok |
| model_046 | dixon2023 | 1046 | 9.76% | 1046 | 9.76% | ok |
| model_047 | reger2023 | 710 | 6.63% | 710 | 6.63% | ok |
| model_048 | wu2025 | 412 | 3.85% | 412 | 3.85% | ok |
| model_049 | xu2026 | 285 | 2.66% | 285 | 2.66% | ok |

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

Only $\Delta P \ge -0.1$ Pa is enforced. Violating points are zeroed; absent predictions stay absent. 0 (model × point) values rejected.

### 2.2 A-type Rules

LST/TST applied only where model and rule contexts match exactly; 40 active points and 40 neighbors, asinh scaling + covariance whitening, distance/sensitivity/flatness/uniqueness gates, worst-rule combination.

Rule/model score arrays produced: **59409**.

| Scope | Passed | Skipped (G2) | Skipped (G4) | Median $|\rho|$ | Flat-skips Σ | Flat-skips median |
|---|---:|---:|---:|---:|---:|---:|
| LST | 25 (51%) | 10 (20%) | 14 (29%) | 0.935 | 5 | 2.500 |
| TST | 29 (59%) | 6 (12%) | 14 (29%) | 0.936 | 16 | 16.000 |
| Global | 54 (55%) | 16 (16%) | 28 (29%) | 0.935 | 21 | 4.000 |

#### Rule LST

| Model | Result | Median $|\rho|$ | Flat-skips |
|---|---|---:|---:|
| carman1937 | skipped (G4) | — | — |
| morcom1946 | passed | 0.966 | 0 (0.0%) |
| leva1949 | skipped (G2) | — | — |
| rose1949 | passed | 0.999 | 0 (0.0%) |
| ergun1952 | passed | 0.936 | 0 (0.0%) |
| wentz1963 | skipped (G2) | — | — |
| kurten1966 | passed | 0.920 | 0 (0.0%) |
| handly1968 | passed | 0.952 | 0 (0.0%) |
| mehta1969 | skipped (G2) | — | — |
| hicks1970 | passed | 0.960 | 0 (0.0%) |
| tallmadge1970 | passed | 0.935 | 0 (0.0%) |
| reichelt1972 | skipped (G4) | — | — |
| kuo1978 | skipped (G2) | — | — |
| macdonald1979 | passed | 0.935 | 4 (0.1%) |
| kta1981 | passed | 0.976 | 0 (0.0%) |
| fahien1983 | skipped (G4) | — | — |
| foscolo1983 | passed | 0.923 | 1 (0.2%) |
| jones1983 | skipped (G2) | — | — |
| meyer1985 | passed | 0.905 | 0 (0.0%) |
| paterson1986 | skipped (G4) | — | — |
| comiti1989 | skipped (G4) | — | — |
| stichlmair1989 | skipped (G4) | — | — |
| watanabe1989 | passed | 0.920 | 0 (0.0%) |
| fand1990 | skipped (G4) | — | — |
| foumeny1993 | skipped (G2) | — | — |
| lee1994 | passed | 0.915 | 0 (0.0%) |
| liu1994 | skipped (G4) | — | — |
| hayes1995 | passed | 0.909 | 0 (0.0%) |
| avontuur1996 | passed | 0.938 | 0 (0.0%) |
| critoph1996 | passed | 0.993 | 0 (0.0%) |
| oneill1997 | skipped (G4) | — | — |
| raichura1999 | skipped (G2) | — | — |
| eisfeld2001 | skipped (G4) | — | — |
| yu2002 | skipped (G2) | — | — |
| felice2004 | passed | 0.953 | 0 (0.0%) |
| nemec2005 | passed | 0.960 | 0 (0.0%) |
| montillet2007 | skipped (G4) | — | — |
| carpinlioglu2008 | passed | 0.958 | 0 (0.0%) |
| ozahi2008 | passed | 0.974 | 0 (0.0%) |
| cheng2011 | skipped (G4) | — | — |
| harrison2013 | skipped (G4) | — | — |
| erdim2015 | passed | 0.981 | 0 (0.0%) |
| guo2017 | skipped (G2) | — | — |
| seckendorff2020 | passed | 0.974 | 0 (0.0%) |
| cheng2021 | skipped (G2) | — | — |
| dixon2023 | skipped (G4) | — | — |
| reger2023 | passed | 0.960 | 0 (0.0%) |
| wu2025 | passed | 0.964 | 0 (0.0%) |
| xu2026 | passed | 0.991 | 0 (0.0%) |

#### Rule TST

| Model | Result | Median $|\rho|$ | Flat-skips |
|---|---|---:|---:|
| carman1937 | skipped (G4) | — | — |
| morcom1946 | passed | 0.967 | 0 (0.0%) |
| leva1949 | skipped (G2) | — | — |
| rose1949 | passed | 0.999 | 0 (0.0%) |
| ergun1952 | passed | 0.938 | 0 (0.0%) |
| wentz1963 | passed | 0.873 | 0 (0.0%) |
| kurten1966 | passed | 0.913 | 0 (0.0%) |
| handly1968 | passed | 0.932 | 0 (0.0%) |
| mehta1969 | skipped (G2) | — | — |
| hicks1970 | passed | 0.954 | 0 (0.0%) |
| tallmadge1970 | passed | 0.927 | 0 (0.0%) |
| reichelt1972 | skipped (G4) | — | — |
| kuo1978 | passed | 0.996 | 0 (0.0%) |
| macdonald1979 | passed | 0.932 | 16 (0.2%) |
| kta1981 | passed | 0.985 | 0 (0.0%) |
| fahien1983 | skipped (G4) | — | — |
| foscolo1983 | passed | 0.914 | 0 (0.0%) |
| jones1983 | skipped (G2) | — | — |
| meyer1985 | passed | 0.905 | 0 (0.0%) |
| paterson1986 | skipped (G4) | — | — |
| comiti1989 | skipped (G4) | — | — |
| stichlmair1989 | skipped (G4) | — | — |
| watanabe1989 | passed | 0.913 | 0 (0.0%) |
| fand1990 | skipped (G4) | — | — |
| foumeny1993 | skipped (G2) | — | — |
| lee1994 | passed | 0.896 | 0 (0.0%) |
| liu1994 | skipped (G4) | — | — |
| hayes1995 | passed | 0.976 | 0 (0.0%) |
| avontuur1996 | passed | 0.935 | 0 (0.0%) |
| critoph1996 | passed | 0.994 | 0 (0.0%) |
| oneill1997 | skipped (G4) | — | — |
| raichura1999 | passed | 0.987 | 0 (0.0%) |
| eisfeld2001 | skipped (G4) | — | — |
| yu2002 | skipped (G2) | — | — |
| felice2004 | passed | 0.974 | 0 (0.0%) |
| nemec2005 | passed | 0.963 | 0 (0.0%) |
| montillet2007 | skipped (G4) | — | — |
| carpinlioglu2008 | passed | 0.956 | 0 (0.0%) |
| ozahi2008 | passed | 0.966 | 0 (0.0%) |
| cheng2011 | skipped (G4) | — | — |
| harrison2013 | skipped (G4) | — | — |
| erdim2015 | passed | 0.981 | 0 (0.0%) |
| guo2017 | skipped (G2) | — | — |
| seckendorff2020 | passed | 0.982 | 0 (0.0%) |
| cheng2021 | passed | 0.989 | 0 (0.0%) |
| dixon2023 | skipped (G4) | — | — |
| reger2023 | passed | 0.956 | 0 (0.0%) |
| wu2025 | passed | 0.974 | 0 (0.0%) |
| xu2026 | passed | 0.994 | 0 (0.0%) |

`Median |ρ|` — local monotonicity: Spearman rank correlation between the rule input and the model output over the 40 nearest neighbors of each point (asinh-scaled, whitened context space). A rule is applied to a model only if its sensitivity exceeds the noise floor $\theta=0.128$ (expected $|\rho|$ under independence); points with $|\rho|$ above the noise floor but in the wrong direction are penalized, weak positive trends are not. `Flat-skips` — positions exempted from scoring because the local output variation lies below the $\Delta P$ noise floor (no usable $\rho$ evidence); they are treated as neutral, not a penalty. Flat-skips medians are calculated among non-zero values only; flat-skip percentages are relative to the in-range scored positions of the same rule-model pair. skipped (G2): insufficient in-range samples or failed global gates; skipped (G4): model context does not match the rule context; failed (G1): non-finite context features. A model affected by several rules takes the worst rule score.

### 2.5 Global Model Scores

Coverage: fraction of in-scope considered points with $v_\mathrm{phys}\ge\tau$; in-scope non-finite predictions fail. Experimental accuracy: dataset-balanced weighted median of $1-|y-\hat y|/\max(|y|,5\,\mathrm{Pa})$ over independent in-scope corpus rows; non-finite predictions score 0. Models without scored evidence take $v_\mathrm{exp}^{(m)}=0.500$: the fallback value, since experimental data occupy 3.3% of the design space (share of $3^6$ equal-population cells over the considered design space holding at least one data row), below the 20% threshold.

| Model | Design points in scope | Failed points in scope | $v_\mathrm{cov}$ | Exp/CFD points in scope | $v_\mathrm{exp}^{(m)}$ |
|---|---:|---:|---:|---:|---:|
| carman1937 | 1068 | 0 | 1.000 | 2107 | 0.556 |
| morcom1946 | 768 | 0 | 1.000 | 1336 | 0.547 |
| leva1949 | 1060 | 0 | 1.000 | 2121 | 0.000 |
| rose1949 | 6363 | 0 | 1.000 | 1798 | -42.914 |
| ergun1952 | 868 | 0 | 1.000 | 177 | 0.792 |
| wentz1963 | 190 | 0 | 1.000 | 0 | 0.500 |
| kurten1966 | 1003 | 0 | 1.000 | 2066 | 0.531 |
| handly1968 | 2059 | 0 | 1.000 | 1190 | 0.586 |
| mehta1969 | 1 | 0 | 1.000 | 0 | 0.500 |
| hicks1970 | 584 | 0 | 1.000 | 1227 | -4692.347 |
| tallmadge1970 | 1070 | 0 | 1.000 | 2148 | 0.477 |
| reichelt1972 | 3201 | 0 | 1.000 | 2121 | 0.478 |
| kuo1978 | 154 | 0 | 1.000 | 8 | 0.456 |
| macdonald1979 | 8127 | 0 | 1.000 | 2207 | 0.341 |
| kta1981 | 167 | 0 | 1.000 | 423 | 0.878 |
| fahien1983 | 1070 | 0 | 1.000 | 2148 | 0.484 |
| foscolo1983 | 944 | 0 | 1.000 | 1376 | 0.407 |
| jones1983 | 15 | 0 | 1.000 | 1 | 0.921 |
| meyer1985 | 9113 | 0 | 1.000 | 2201 | 0.410 |
| paterson1986 | 85 | 0 | 1.000 | 1781 | 0.490 |
| comiti1989 | 360 | 0 | 1.000 | 345 | -5.128 |
| stichlmair1989 | 951 | 170 | 0.821 | 0 | 0.500 |
| watanabe1989 | 1003 | 0 | 1.000 | 2066 | 0.531 |
| fand1990 | 306 | 0 | 1.000 | 165 | 0.352 |
| foumeny1993 | 3 | 0 | 1.000 | 0 | 0.500 |
| lee1994 | 1070 | 0 | 1.000 | 2148 | 0.271 |
| liu1994 | 904 | 0 | 1.000 | 1951 | 0.004 |
| hayes1995 | 160 | 0 | 1.000 | 1269 | -49.423 |
| avontuur1996 | 1015 | 0 | 1.000 | 2055 | 0.581 |
| critoph1996 | 101 | 0 | 1.000 | 0 | 0.500 |
| oneill1997 | 1046 | 0 | 1.000 | 1390 | 0.682 |
| raichura1999 | 42 | 0 | 1.000 | 1191 | -3.262 |
| eisfeld2001 | 4280 | 0 | 1.000 | 2151 | 0.547 |
| yu2002 | 7 | 0 | 1.000 | 0 | 0.500 |
| felice2004 | 52 | 0 | 1.000 | 89 | 0.364 |
| nemec2005 | 351 | 0 | 1.000 | 653 | -0.407 |
| montillet2007 | 115 | 0 | 1.000 | 254 | 0.227 |
| carpinlioglu2008 | 395 | 0 | 1.000 | 9 | 0.679 |
| ozahi2008 | 388 | 0 | 1.000 | 52 | 0.640 |
| cheng2011 | 1025 | 0 | 1.000 | 2096 | 0.564 |
| harrison2013 | 1001 | 0 | 1.000 | 797 | 0.884 |
| erdim2015 | 60 | 0 | 1.000 | 12 | 0.473 |
| guo2017 | 2 | 0 | 1.000 | 41 | -4.765 |
| seckendorff2020 | 103 | 0 | 1.000 | 0 | 0.500 |
| cheng2021 | 71 | 0 | 1.000 | 45 | 0.973 |
| dixon2023 | 1046 | 0 | 1.000 | 1999 | 0.538 |
| reger2023 | 710 | 0 | 1.000 | 1664 | 0.495 |
| wu2025 | 412 | 0 | 1.000 | 1888 | 0.210 |
| xu2026 | 285 | 0 | 1.000 | 0 | 0.500 |

Champion–data agreement per dataset, $q=\operatorname*{median}_{e\in\mathcal{E}_{dm}}\!\left(1-\frac{|y_e-\hat y_e|}{\max(|y_e|,5\,\mathrm{Pa})}\right)$, where $\mathcal{E}_{dm}$ are the leakage-admitted in-scope points of dataset $d$ for model $m (datasets of one facility are reported separately, e.g. the nikitin2026 blower and compressor runs). One failed dataset is a single vote in the dataset-balanced $v_\mathrm{exp}^{(m)}$ and may stay hidden there; this table exposes it. "—" marks datasets with no in-scope points; "excl." marks datasets where the model is in scope but the dataset is its own fit source (leakage-excluded).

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

### 2.9 Champion Selection

Highest $S_i=v_{\mathrm{phys},i}v_{\mathrm{cov}}^{(m)}v_{\mathrm{exp}}^{(m)}$ wins among $S_i\ge0.5$. Exact score ties break by $v_{\mathrm{phys},i}$, then context size, then year descending.

**11** champions selected; **4840/10715** considered points have a champion (45.2%).

| Champion | Points | Share of covered |
|---|---:|---:|
| eisfeld2001 | 1669 | 34.5% |
| handly1968 | 1402 | 29.0% |
| harrison2013 | 988 | 20.4% |
| carpinlioglu2008 | 353 | 7.3% |
| xu2026 | 231 | 4.8% |
| cheng2021 | 71 | 1.5% |
| critoph1996 | 59 | 1.2% |
| oneill1997 | 39 | 0.8% |
| *Other champions with shares <0.5%* | 28 | 0.6% |

![Validity distribution](report_images/validity_histogram.png)

Coverage per input parameter over the considered design space. Bars are equal-count deciles, so their widths reflect the sampling density: log-scaled parameters ($L$, $D_p$, $U_s$) produce narrow bars bunched at the low end and a wide upper-tail bar under linear axes; duplicate quantile edges (parameter plateaus) are merged into wider bars.

![Coverage profiles](report_images/coverage_profiles.png)

## 3. Gap Detection

Blind iff champion ΔP is absent or final validity $S_i<0.5$. Considered points: 10715; blind: 5875 (54.8%).

### 3.1 Blind-Spot Rules

| Size   | Confidence   | Blind Spot Ranges                                                                               | Absolute Envelope                                             |
|:-------|:-------------|:------------------------------------------------------------------------------------------------|:--------------------------------------------------------------|
| 17.4%  | 95.7%        | $\phi_s ≤ 0.673$ AND $\varepsilon > 0.399$ AND $\varepsilon ≤ 0.571$                            | L ∈ [0.11, 9.99] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 49.8] mm  |
| 14.7%  | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.396$ AND $U_s ≤ 0.055$                                      | L ∈ [0.11, 10.00] m; D ∈ [0.05, 4.99] m; D_p ∈ [2.0, 50.0] mm |
| 11.1%  | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.396$ AND $\varepsilon ≤ 0.581$ AND $U_s ≤ 0.0829$           | L ∈ [0.11, 9.99] m; D ∈ [0.05, 4.97] m; D_p ∈ [2.0, 50.0] mm  |
| 10.6%  | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.64$                                                         | L ∈ [0.12, 10.00] m; D ∈ [0.05, 4.99] m; D_p ∈ [2.0, 50.0] mm |
| 9.8%   | 98.0%        | $\phi_s > 0.679$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.396$ AND $U_s ≤ 0.174$                 | L ∈ [0.11, 9.98] m; D ∈ [0.05, 4.99] m; D_p ∈ [2.0, 50.0] mm  |
| 9.0%   | 76.0%        | $\phi_s > 0.578$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.571$ AND $\varepsilon ≤ 0.64$          | L ∈ [0.12, 9.98] m; D ∈ [0.05, 4.99] m; D_p ∈ [2.0, 49.4] mm  |
| 8.9%   | 100.0%       | $\phi_s ≤ 0.679$ AND $\varepsilon > 0.396$ AND $\varepsilon ≤ 0.577$ AND $U_s ≤ 0.174$          | L ∈ [0.12, 9.99] m; D ∈ [0.05, 4.91] m; D_p ∈ [2.0, 49.6] mm  |
| 7.3%   | 99.2%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.581$ AND $U_s ≤ 0.0829$                                     | L ∈ [0.12, 10.00] m; D ∈ [0.05, 4.99] m; D_p ∈ [2.0, 49.7] mm |
| 5.9%   | 98.4%        | $\phi_s ≤ 0.679$ AND $\varepsilon > 0.577$ AND $U_s ≤ 0.174$                                    | L ∈ [0.13, 10.00] m; D ∈ [0.05, 4.92] m; D_p ∈ [2.0, 49.7] mm |
| 5.4%   | 91.9%        | $\phi_s > 0.695$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.398$ AND $\varepsilon ≤ 0.484$         | L ∈ [0.11, 9.98] m; D ∈ [0.05, 4.98] m; D_p ∈ [2.0, 50.0] mm  |
| 4.9%   | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.56$ AND $L/D ≤ 1.45$                                        | L ∈ [0.12, 7.13] m; D ∈ [0.10, 4.99] m; D_p ∈ [2.0, 50.0] mm  |
| 4.5%   | 86.6%        | $\phi_s ≤ 0.695$ AND $\varepsilon ≤ 0.399$                                                      | L ∈ [0.11, 9.99] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.1, 49.8] mm  |
| 3.4%   | 85.9%        | $\phi_s > 0.582$ AND $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.56$ AND $U_s ≤ 0.613$ AND $L/D ≤ 1.45$ | L ∈ [0.11, 7.02] m; D ∈ [0.08, 5.00] m; D_p ∈ [2.0, 50.0] mm  |
| 3.2%   | 100.0%       | $\phi_s ≤ 0.578$ AND $\varepsilon > 0.571$ AND $\varepsilon ≤ 0.64$                             | L ∈ [0.13, 9.76] m; D ∈ [0.06, 4.97] m; D_p ∈ [2.1, 49.7] mm  |
| 3.0%   | 82.2%        | $\phi_s > 0.695$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.521$ AND $\varepsilon ≤ 0.571$         | L ∈ [0.11, 9.99] m; D ∈ [0.05, 4.99] m; D_p ∈ [2.1, 50.0] mm  |
| 2.9%   | 90.9%        | $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.396$ AND $U_s ≤ 0.174$                                      | L ∈ [0.15, 9.99] m; D ∈ [0.06, 4.94] m; D_p ∈ [2.1, 49.2] mm  |
| 2.4%   | 84.6%        | $\phi_s > 0.695$ AND $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.398$                                   | L ∈ [0.12, 9.87] m; D ∈ [0.05, 4.94] m; D_p ∈ [2.0, 49.2] mm  |
| 2.3%   | 93.0%        | $\phi_s > 0.673$ AND $\phi_s ≤ 0.695$ AND $\varepsilon > 0.399$ AND $\varepsilon ≤ 0.571$       | L ∈ [0.17, 9.92] m; D ∈ [0.07, 4.90] m; D_p ∈ [2.0, 49.6] mm  |
| 2.1%   | 91.3%        | $\phi_s > 0.695$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.484$ AND $\varepsilon ≤ 0.521$         | L ∈ [0.17, 9.88] m; D ∈ [0.05, 4.96] m; D_p ∈ [2.1, 49.6] mm  |
| 1.9%   | 84.7%        | $\phi_s ≤ 0.582$ AND $\varepsilon ≤ 0.56$ AND $L/D ≤ 1.45$                                      | L ∈ [0.11, 6.72] m; D ∈ [0.11, 4.96] m; D_p ∈ [2.0, 48.3] mm  |


**m=16 refinement continues**: A-rule Δ6.91pp; blind CI halfwidth 0.946pp>0.548297pp.

