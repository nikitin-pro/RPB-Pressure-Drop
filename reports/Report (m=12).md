# Refinement iteration m=12

## 1. Dataset Generation — Sobol m=12

- Sampled Sobol points: **4096** ($m=12$, seed 20260928).
- Considered space $|\mathcal I|_\mathrm{cons}$ after $D,L,D_p$ manufacturability bounds: **671** (16.4%).
- Bounds: $D=[0.05, 5.0]$ m, $L=[0.1, 10.0]$ m, $D_p=[2.0, 50.0]$ mm; sampled ratios remain $L/D$ and $D_p/D$.
- Reference gas: $\rho=1.177$ kg/m³, $\mu=1.823e-05$ Pa·s.
- Legacy-only arguments fixed to dry defaults: $\varepsilon_L=U_L=R_{L/G}=0$, water at 25 °C, $\sigma_p=0.055$ N/m. These are call compatibility defaults, not sampled dimensions.
- Predicted $\Delta P$ includes the isothermal compressible-flow correction; measured data are not corrected again.
- Registered/evaluated source models: **49**; unresolved: **0**.

| ID | Model | Finite points | Finite coverage | Claimed in-scope points | In-scope coverage | Status |
|---|---|---:|---:|---:|---:|---|
| model_001 | carman1937 | 64 | 9.54% | 64 | 9.54% | ok |
| model_002 | morcom1946 | 46 | 6.86% | 46 | 6.86% | ok |
| model_003 | leva1949 | 63 | 9.39% | 63 | 9.39% | ok |
| model_004 | rose1949 | 395 | 58.87% | 395 | 58.87% | ok |
| model_005 | ergun1952 | 52 | 7.75% | 52 | 7.75% | ok |
| model_006 | wentz1963 | 10 | 1.49% | 10 | 1.49% | ok |
| model_007 | kurten1966 | 58 | 8.64% | 58 | 8.64% | ok |
| model_008 | handly1968 | 136 | 20.27% | 136 | 20.27% | ok |
| model_009 | mehta1969 | 0 | 0.00% | 0 | 0.00% | ok |
| model_010 | hicks1970 | 34 | 5.07% | 34 | 5.07% | ok |
| model_011 | tallmadge1970 | 64 | 9.54% | 64 | 9.54% | ok |
| model_012 | reichelt1972 | 207 | 30.85% | 207 | 30.85% | ok |
| model_013 | kuo1978 | 6 | 0.89% | 6 | 0.89% | ok |
| model_014 | macdonald1979 | 512 | 76.30% | 512 | 76.30% | ok |
| model_015 | kta1981 | 12 | 1.79% | 12 | 1.79% | ok |
| model_016 | fahien1983 | 64 | 9.54% | 64 | 9.54% | ok |
| model_017 | foscolo1983 | 54 | 8.05% | 54 | 8.05% | ok |
| model_018 | jones1983 | 1 | 0.15% | 1 | 0.15% | ok |
| model_019 | meyer1985 | 558 | 83.16% | 558 | 83.16% | ok |
| model_020 | paterson1986 | 3 | 0.45% | 3 | 0.45% | ok |
| model_021 | comiti1989 | 24 | 3.58% | 24 | 3.58% | ok |
| model_022 | stichlmair1989 | 57 | 8.49% | 63 | 9.39% | ok |
| model_023 | watanabe1989 | 58 | 8.64% | 58 | 8.64% | ok |
| model_024 | fand1990 | 19 | 2.83% | 19 | 2.83% | ok |
| model_025 | foumeny1993 | 0 | 0.00% | 0 | 0.00% | ok |
| model_026 | lee1994 | 64 | 9.54% | 64 | 9.54% | ok |
| model_027 | liu1994 | 54 | 8.05% | 54 | 8.05% | ok |
| model_028 | hayes1995 | 13 | 1.94% | 13 | 1.94% | ok |
| model_029 | avontuur1996 | 58 | 8.64% | 58 | 8.64% | ok |
| model_030 | critoph1996 | 4 | 0.60% | 4 | 0.60% | ok |
| model_031 | oneill1997 | 62 | 9.24% | 62 | 9.24% | ok |
| model_032 | raichura1999 | 3 | 0.45% | 3 | 0.45% | ok |
| model_033 | eisfeld2001 | 275 | 40.98% | 275 | 40.98% | ok |
| model_034 | yu2002 | 1 | 0.15% | 1 | 0.15% | ok |
| model_035 | felice2004 | 4 | 0.60% | 4 | 0.60% | ok |
| model_036 | nemec2005 | 24 | 3.58% | 24 | 3.58% | ok |
| model_037 | montillet2007 | 3 | 0.45% | 3 | 0.45% | ok |
| model_038 | carpinlioglu2008 | 22 | 3.28% | 22 | 3.28% | ok |
| model_039 | ozahi2008 | 22 | 3.28% | 22 | 3.28% | ok |
| model_040 | cheng2011 | 59 | 8.79% | 59 | 8.79% | ok |
| model_041 | harrison2013 | 61 | 9.09% | 61 | 9.09% | ok |
| model_042 | erdim2015 | 4 | 0.60% | 4 | 0.60% | ok |
| model_043 | guo2017 | 0 | 0.00% | 0 | 0.00% | ok |
| model_044 | seckendorff2020 | 5 | 0.75% | 5 | 0.75% | ok |
| model_045 | cheng2021 | 1 | 0.15% | 1 | 0.15% | ok |
| model_046 | dixon2023 | 62 | 9.24% | 62 | 9.24% | ok |
| model_047 | reger2023 | 34 | 5.07% | 34 | 5.07% | ok |
| model_048 | wu2025 | 22 | 3.28% | 22 | 3.28% | ok |
| model_049 | xu2026 | 19 | 2.83% | 19 | 2.83% | ok |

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

Rule/model score arrays produced: **3197**.

| Scope | Passed | Skipped (G2) | Skipped (G4) | Median $|\rho|$ | Flat-skips Σ | Flat-skips median |
|---|---:|---:|---:|---:|---:|---:|
| LST | 10 (20%) | 25 (51%) | 14 (29%) | 0.912 | 0 | — |
| TST | 12 (24%) | 23 (47%) | 14 (29%) | 0.933 | 0 | — |
| Global | 22 (22%) | 48 (49%) | 28 (29%) | 0.926 | 0 | — |

#### Rule LST

| Model | Result | Median $|\rho|$ | Flat-skips |
|---|---|---:|---:|
| carman1937 | skipped (G4) | — | — |
| morcom1946 | passed | 0.936 | 0 (0.0%) |
| leva1949 | skipped (G2) | — | — |
| rose1949 | passed | 0.995 | 0 (0.0%) |
| ergun1952 | passed | 0.895 | 0 (0.0%) |
| wentz1963 | skipped (G2) | — | — |
| kurten1966 | passed | 0.898 | 0 (0.0%) |
| handly1968 | skipped (G2) | — | — |
| mehta1969 | skipped (G2) | — | — |
| hicks1970 | skipped (G2) | — | — |
| tallmadge1970 | passed | 0.902 | 0 (0.0%) |
| reichelt1972 | skipped (G4) | — | — |
| kuo1978 | skipped (G2) | — | — |
| macdonald1979 | passed | 0.922 | 0 (0.0%) |
| kta1981 | skipped (G2) | — | — |
| fahien1983 | skipped (G4) | — | — |
| foscolo1983 | skipped (G2) | — | — |
| jones1983 | skipped (G2) | — | — |
| meyer1985 | passed | 0.905 | 0 (0.0%) |
| paterson1986 | skipped (G4) | — | — |
| comiti1989 | skipped (G4) | — | — |
| stichlmair1989 | skipped (G4) | — | — |
| watanabe1989 | passed | 0.898 | 0 (0.0%) |
| fand1990 | skipped (G4) | — | — |
| foumeny1993 | skipped (G2) | — | — |
| lee1994 | passed | 0.912 | 0 (0.0%) |
| liu1994 | skipped (G4) | — | — |
| hayes1995 | skipped (G2) | — | — |
| avontuur1996 | passed | 0.901 | 0 (0.0%) |
| critoph1996 | skipped (G2) | — | — |
| oneill1997 | skipped (G4) | — | — |
| raichura1999 | skipped (G2) | — | — |
| eisfeld2001 | skipped (G4) | — | — |
| yu2002 | skipped (G2) | — | — |
| felice2004 | skipped (G2) | — | — |
| nemec2005 | skipped (G2) | — | — |
| montillet2007 | skipped (G4) | — | — |
| carpinlioglu2008 | skipped (G2) | — | — |
| ozahi2008 | skipped (G2) | — | — |
| cheng2011 | skipped (G4) | — | — |
| harrison2013 | skipped (G4) | — | — |
| erdim2015 | skipped (G2) | — | — |
| guo2017 | skipped (G2) | — | — |
| seckendorff2020 | skipped (G2) | — | — |
| cheng2021 | skipped (G2) | — | — |
| dixon2023 | skipped (G4) | — | — |
| reger2023 | skipped (G2) | — | — |
| wu2025 | skipped (G2) | — | — |
| xu2026 | skipped (G2) | — | — |

#### Rule TST

| Model | Result | Median $|\rho|$ | Flat-skips |
|---|---|---:|---:|
| carman1937 | skipped (G4) | — | — |
| morcom1946 | passed | 0.955 | 0 (0.0%) |
| leva1949 | skipped (G2) | — | — |
| rose1949 | passed | 0.997 | 0 (0.0%) |
| ergun1952 | passed | 0.937 | 0 (0.0%) |
| wentz1963 | skipped (G2) | — | — |
| kurten1966 | passed | 0.919 | 0 (0.0%) |
| handly1968 | passed | 0.939 | 0 (0.0%) |
| mehta1969 | skipped (G2) | — | — |
| hicks1970 | skipped (G2) | — | — |
| tallmadge1970 | passed | 0.931 | 0 (0.0%) |
| reichelt1972 | skipped (G4) | — | — |
| kuo1978 | skipped (G2) | — | — |
| macdonald1979 | passed | 0.933 | 0 (0.0%) |
| kta1981 | skipped (G2) | — | — |
| fahien1983 | skipped (G4) | — | — |
| foscolo1983 | passed | 0.937 | 0 (0.0%) |
| jones1983 | skipped (G2) | — | — |
| meyer1985 | passed | 0.912 | 0 (0.0%) |
| paterson1986 | skipped (G4) | — | — |
| comiti1989 | skipped (G4) | — | — |
| stichlmair1989 | skipped (G4) | — | — |
| watanabe1989 | passed | 0.919 | 0 (0.0%) |
| fand1990 | skipped (G4) | — | — |
| foumeny1993 | skipped (G2) | — | — |
| lee1994 | passed | 0.887 | 0 (0.0%) |
| liu1994 | skipped (G4) | — | — |
| hayes1995 | skipped (G2) | — | — |
| avontuur1996 | passed | 0.939 | 0 (0.0%) |
| critoph1996 | skipped (G2) | — | — |
| oneill1997 | skipped (G4) | — | — |
| raichura1999 | skipped (G2) | — | — |
| eisfeld2001 | skipped (G4) | — | — |
| yu2002 | skipped (G2) | — | — |
| felice2004 | skipped (G2) | — | — |
| nemec2005 | skipped (G2) | — | — |
| montillet2007 | skipped (G4) | — | — |
| carpinlioglu2008 | skipped (G2) | — | — |
| ozahi2008 | skipped (G2) | — | — |
| cheng2011 | skipped (G4) | — | — |
| harrison2013 | skipped (G4) | — | — |
| erdim2015 | skipped (G2) | — | — |
| guo2017 | skipped (G2) | — | — |
| seckendorff2020 | skipped (G2) | — | — |
| cheng2021 | skipped (G2) | — | — |
| dixon2023 | skipped (G4) | — | — |
| reger2023 | skipped (G2) | — | — |
| wu2025 | skipped (G2) | — | — |
| xu2026 | skipped (G2) | — | — |

`Median |ρ|` — local monotonicity: Spearman rank correlation between the rule input and the model output over the 40 nearest neighbors of each point (asinh-scaled, whitened context space). A rule is applied to a model only if its sensitivity exceeds the noise floor $\theta=0.128$ (expected $|\rho|$ under independence); points with $|\rho|$ above the noise floor but in the wrong direction are penalized, weak positive trends are not. `Flat-skips` — positions exempted from scoring because the local output variation lies below the $\Delta P$ noise floor (no usable $\rho$ evidence); they are treated as neutral, not a penalty. Flat-skips medians are calculated among non-zero values only; flat-skip percentages are relative to the in-range scored positions of the same rule-model pair. skipped (G2): insufficient in-range samples or failed global gates; skipped (G4): model context does not match the rule context; failed (G1): non-finite context features. A model affected by several rules takes the worst rule score.

### 2.5 Global Model Scores

Coverage: fraction of in-scope considered points with $v_\mathrm{phys}\ge\tau$; in-scope non-finite predictions fail. Experimental accuracy: dataset-balanced weighted median of $1-|y-\hat y|/\max(|y|,5\,\mathrm{Pa})$ over independent in-scope corpus rows; non-finite predictions score 0. Models without scored evidence take $v_\mathrm{exp}^{(m)}=0.500$: the fallback value, since experimental data occupy 3.0% of the design space (share of $3^6$ equal-population cells over the considered design space holding at least one data row), below the 20% threshold.

| Model | Design points in scope | Failed points in scope | $v_\mathrm{cov}$ | Exp/CFD points in scope | $v_\mathrm{exp}^{(m)}$ |
|---|---:|---:|---:|---:|---:|
| carman1937 | 64 | 0 | 1.000 | 2107 | 0.556 |
| morcom1946 | 46 | 0 | 1.000 | 1336 | 0.547 |
| leva1949 | 63 | 0 | 1.000 | 2121 | 0.000 |
| rose1949 | 395 | 0 | 1.000 | 1798 | -42.914 |
| ergun1952 | 52 | 0 | 1.000 | 177 | 0.792 |
| wentz1963 | 10 | 0 | 1.000 | 0 | 0.500 |
| kurten1966 | 58 | 0 | 1.000 | 2066 | 0.531 |
| handly1968 | 136 | 0 | 1.000 | 1190 | 0.586 |
| mehta1969 | 0 | 0 | 1.000 | 0 | 0.500 |
| hicks1970 | 34 | 0 | 1.000 | 1227 | -4692.347 |
| tallmadge1970 | 64 | 0 | 1.000 | 2148 | 0.477 |
| reichelt1972 | 207 | 0 | 1.000 | 2121 | 0.478 |
| kuo1978 | 6 | 0 | 1.000 | 8 | 0.456 |
| macdonald1979 | 512 | 0 | 1.000 | 2207 | 0.341 |
| kta1981 | 12 | 0 | 1.000 | 423 | 0.878 |
| fahien1983 | 64 | 0 | 1.000 | 2148 | 0.484 |
| foscolo1983 | 54 | 0 | 1.000 | 1376 | 0.407 |
| jones1983 | 1 | 0 | 1.000 | 1 | 0.921 |
| meyer1985 | 558 | 0 | 1.000 | 2201 | 0.410 |
| paterson1986 | 3 | 0 | 1.000 | 1781 | 0.490 |
| comiti1989 | 24 | 0 | 1.000 | 345 | -5.128 |
| stichlmair1989 | 63 | 6 | 0.905 | 0 | 0.500 |
| watanabe1989 | 58 | 0 | 1.000 | 2066 | 0.531 |
| fand1990 | 19 | 0 | 1.000 | 165 | 0.352 |
| foumeny1993 | 0 | 0 | 1.000 | 0 | 0.500 |
| lee1994 | 64 | 0 | 1.000 | 2148 | 0.271 |
| liu1994 | 54 | 0 | 1.000 | 1951 | 0.004 |
| hayes1995 | 13 | 0 | 1.000 | 1269 | -49.423 |
| avontuur1996 | 58 | 0 | 1.000 | 2055 | 0.581 |
| critoph1996 | 4 | 0 | 1.000 | 0 | 0.500 |
| oneill1997 | 62 | 0 | 1.000 | 1390 | 0.682 |
| raichura1999 | 3 | 0 | 1.000 | 1191 | -3.262 |
| eisfeld2001 | 275 | 0 | 1.000 | 2151 | 0.547 |
| yu2002 | 1 | 0 | 1.000 | 0 | 0.500 |
| felice2004 | 4 | 0 | 1.000 | 89 | 0.364 |
| nemec2005 | 24 | 0 | 1.000 | 653 | -0.407 |
| montillet2007 | 3 | 0 | 1.000 | 254 | 0.227 |
| carpinlioglu2008 | 22 | 0 | 1.000 | 9 | 0.679 |
| ozahi2008 | 22 | 0 | 1.000 | 52 | 0.640 |
| cheng2011 | 59 | 0 | 1.000 | 2096 | 0.564 |
| harrison2013 | 61 | 0 | 1.000 | 797 | 0.884 |
| erdim2015 | 4 | 0 | 1.000 | 12 | 0.473 |
| guo2017 | 0 | 0 | 1.000 | 41 | -4.765 |
| seckendorff2020 | 5 | 0 | 1.000 | 0 | 0.500 |
| cheng2021 | 1 | 0 | 1.000 | 45 | 0.973 |
| dixon2023 | 62 | 0 | 1.000 | 1999 | 0.538 |
| reger2023 | 34 | 0 | 1.000 | 1664 | 0.495 |
| wu2025 | 22 | 0 | 1.000 | 1888 | 0.210 |
| xu2026 | 19 | 0 | 1.000 | 0 | 0.500 |

Champion–data agreement per dataset, $q=\operatorname*{median}_{e\in\mathcal{E}_{dm}}\!\left(1-\frac{|y_e-\hat y_e|}{\max(|y_e|,5\,\mathrm{Pa})}\right)$, where $\mathcal{E}_{dm}$ are the leakage-admitted in-scope points of dataset $d$ for model $m (datasets of one facility are reported separately, e.g. the nikitin2026 blower and compressor runs). One failed dataset is a single vote in the dataset-balanced $v_\mathrm{exp}^{(m)}$ and may stay hidden there; this table exposes it. "—" marks datasets with no in-scope points; "excl." marks datasets where the model is in scope but the dataset is its own fit source (leakage-excluded).

| Champion | foumeny1993a | foumeny1993b | raichura1999 | carpinlioglu2008 | cheng2011 | nikitin2026blower | nikitin2026compressor | xu2026 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| eisfeld2001 | 0.808 | 0.854 | 0.901 | 0.677 | -0.049 | 0.542 | -0.844 | 0.203 |
| handly1968 | 0.942 | 0.922 | 0.947 | 0.602 | 0.346 | 0.532 | -2.802 | 0.166 |
| harrison2013 | 0.866 | 0.890 | 0.947 | — | — | — | -0.475 | — |
| carpinlioglu2008 | — | — | 0.679 | excl. | — | — | — | — |
| xu2026 | — | — | — | — | — | — | — | excl. |
| critoph1996 | — | — | — | — | — | — | — | — |
| kta1981 | 0.944 | 0.946 | 0.932 | — | — | — | -3.719 | — |
| jones1983 | — | 0.921 | — | — | — | — | — | — |
| avontuur1996 | 0.785 | 0.851 | 0.882 | 0.595 | — | 0.535 | -0.637 | — |
| cheng2021 | — | — | — | — | 0.973 | — | — | — |

### 2.9 Champion Selection

Highest $S_i=v_{\mathrm{phys},i}v_{\mathrm{cov}}^{(m)}v_{\mathrm{exp}}^{(m)}$ wins among $S_i\ge0.5$. Exact score ties break by $v_{\mathrm{phys},i}$, then context size, then year descending.

**10** champions selected; **303/671** considered points have a champion (45.2%).

| Champion | Points | Share of covered |
|---|---:|---:|
| eisfeld2001 | 106 | 35.0% |
| handly1968 | 98 | 32.3% |
| harrison2013 | 60 | 19.8% |
| carpinlioglu2008 | 21 | 6.9% |
| xu2026 | 12 | 4.0% |
| critoph1996 | 2 | 0.7% |
| *Other champions with shares <0.5%* | 4 | 1.3% |

![Validity distribution](report_images/validity_histogram.png)

Coverage per input parameter over the considered design space. Bars are equal-count deciles, so their widths reflect the sampling density: log-scaled parameters ($L$, $D_p$, $U_s$) produce narrow bars bunched at the low end and a wide upper-tail bar under linear axes; duplicate quantile edges (parameter plateaus) are merged into wider bars.

![Coverage profiles](report_images/coverage_profiles.png)

## 3. Gap Detection

Blind iff champion ΔP is absent or final validity $S_i<0.5$. Considered points: 671; blind: 368 (54.8%).

### 3.1 Blind-Spot Rules

| Size   | Confidence   | Blind Spot Ranges                                                                                       | Absolute Envelope                                            |
|:-------|:-------------|:--------------------------------------------------------------------------------------------------------|:-------------------------------------------------------------|
| 29.7%  | 93.0%        | $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.57$ AND $L/D ≤ 6.67$                                                | L ∈ [0.12, 9.99] m; D ∈ [0.07, 4.96] m; D_p ∈ [2.0, 49.8] mm |
| 23.8%  | 100.0%       | $\phi_s ≤ 0.782$ AND $U_s ≤ 0.126$                                                                      | L ∈ [0.25, 9.99] m; D ∈ [0.06, 4.93] m; D_p ∈ [2.0, 49.4] mm |
| 10.3%  | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.645$                                                                | L ∈ [0.25, 9.80] m; D ∈ [0.08, 4.75] m; D_p ∈ [2.2, 49.6] mm |
| 7.0%   | 87.2%        | $\phi_s > 0.581$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.57$ AND $\varepsilon ≤ 0.645$ AND $L/D ≤ 5.72$ | L ∈ [0.18, 8.43] m; D ∈ [0.10, 4.87] m; D_p ∈ [2.1, 49.4] mm |
| 6.9%   | 95.7%        | $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.57$ AND $L/D > 6.67$                                                | L ∈ [0.86, 9.96] m; D ∈ [0.06, 1.29] m; D_p ∈ [2.3, 48.9] mm |
| 3.9%   | 96.2%        | $\phi_s ≤ 0.621$ AND $L/D ≤ 1.39$                                                                       | L ∈ [0.18, 6.31] m; D ∈ [0.16, 4.96] m; D_p ∈ [2.5, 45.2] mm |
| 3.4%   | 100.0%       | $\phi_s ≤ 0.581$ AND $\varepsilon > 0.57$ AND $\varepsilon ≤ 0.645$                                     | L ∈ [0.52, 8.73] m; D ∈ [0.13, 3.71] m; D_p ∈ [2.5, 48.8] mm |
| 2.8%   | 78.9%        | $\phi_s > 0.621$ AND $\phi_s ≤ 0.8$ AND $L/D ≤ 1.39$ AND $D_p/D ≤ 0.00607$                              | L ∈ [0.73, 6.10] m; D ∈ [0.69, 4.75] m; D_p ∈ [3.9, 24.0] mm |
| 1.0%   | 85.7%        | $\phi_s > 0.782$ AND $\phi_s ≤ 0.8$ AND $U_s ≤ 0.126$                                                   | L ∈ [0.63, 9.09] m; D ∈ [0.19, 1.92] m; D_p ∈ [2.2, 30.5] mm |


**m=12 refinement continues**: champion TV 0.025>0.02; A-rule Δ0.44pp; blind Δ0.0033; blind CI halfwidth 3.811pp>0.548435pp.

