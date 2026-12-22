# Refinement iteration m=19

## 1. Dataset Generation — Sobol m=19

- Sampled Sobol points: **524288** ($m=19$, seed 20260928).
- Considered space $|\mathcal I|_\mathrm{cons}$ after $D,L,D_p$ manufacturability bounds: **85737** (16.4%).
- Bounds: $D=[0.05, 5.0]$ m, $L=[0.1, 10.0]$ m, $D_p=[2.0, 50.0]$ mm; sampled ratios remain $L/D$ and $D_p/D$.
- Reference gas: $\rho=1.177$ kg/m³, $\mu=1.823e-05$ Pa·s.
- Legacy-only arguments fixed to dry defaults: $\varepsilon_L=U_L=R_{L/G}=0$, water at 25 °C, $\sigma_p=0.055$ N/m. These are call compatibility defaults, not sampled dimensions.
- Predicted $\Delta P$ includes the isothermal compressible-flow correction; measured data are not corrected again.
- Registered/evaluated source models: **49**; unresolved: **0**.

| ID | Model | Finite points | Finite coverage | Claimed in-scope points | In-scope coverage | Status |
|---|---|---:|---:|---:|---:|---|
| model_001 | carman1937 | 8569 | 9.99% | 8569 | 9.99% | ok |
| model_002 | morcom1946 | 6164 | 7.19% | 6164 | 7.19% | ok |
| model_003 | leva1949 | 8524 | 9.94% | 8524 | 9.94% | ok |
| model_004 | rose1949 | 50951 | 59.43% | 50951 | 59.43% | ok |
| model_005 | ergun1952 | 7003 | 8.17% | 7003 | 8.17% | ok |
| model_006 | wentz1963 | 1535 | 1.79% | 1535 | 1.79% | ok |
| model_007 | kurten1966 | 8064 | 9.41% | 8064 | 9.41% | ok |
| model_008 | handly1968 | 16490 | 19.23% | 16490 | 19.23% | ok |
| model_009 | mehta1969 | 21 | 0.02% | 21 | 0.02% | ok |
| model_010 | hicks1970 | 4634 | 5.40% | 4634 | 5.40% | ok |
| model_011 | tallmadge1970 | 8586 | 10.01% | 8586 | 10.01% | ok |
| model_012 | reichelt1972 | 25681 | 29.95% | 25681 | 29.95% | ok |
| model_013 | kuo1978 | 1216 | 1.42% | 1216 | 1.42% | ok |
| model_014 | macdonald1979 | 65212 | 76.06% | 65212 | 76.06% | ok |
| model_015 | kta1981 | 1382 | 1.61% | 1382 | 1.61% | ok |
| model_016 | fahien1983 | 8586 | 10.01% | 8586 | 10.01% | ok |
| model_017 | foscolo1983 | 7578 | 8.84% | 7578 | 8.84% | ok |
| model_018 | jones1983 | 122 | 0.14% | 122 | 0.14% | ok |
| model_019 | meyer1985 | 73203 | 85.38% | 73203 | 85.38% | ok |
| model_020 | paterson1986 | 678 | 0.79% | 678 | 0.79% | ok |
| model_021 | comiti1989 | 2929 | 3.42% | 2929 | 3.42% | ok |
| model_022 | stichlmair1989 | 6161 | 7.19% | 7549 | 8.80% | ok |
| model_023 | watanabe1989 | 8064 | 9.41% | 8064 | 9.41% | ok |
| model_024 | fand1990 | 2434 | 2.84% | 2434 | 2.84% | ok |
| model_025 | foumeny1993 | 11 | 0.01% | 11 | 0.01% | ok |
| model_026 | lee1994 | 8586 | 10.01% | 8586 | 10.01% | ok |
| model_027 | liu1994 | 7245 | 8.45% | 7245 | 8.45% | ok |
| model_028 | hayes1995 | 1259 | 1.47% | 1259 | 1.47% | ok |
| model_029 | avontuur1996 | 8159 | 9.52% | 8159 | 9.52% | ok |
| model_030 | critoph1996 | 761 | 0.89% | 761 | 0.89% | ok |
| model_031 | oneill1997 | 8392 | 9.79% | 8392 | 9.79% | ok |
| model_032 | raichura1999 | 314 | 0.37% | 314 | 0.37% | ok |
| model_033 | eisfeld2001 | 34291 | 40.00% | 34291 | 40.00% | ok |
| model_034 | yu2002 | 62 | 0.07% | 62 | 0.07% | ok |
| model_035 | felice2004 | 422 | 0.49% | 422 | 0.49% | ok |
| model_036 | nemec2005 | 2775 | 3.24% | 2775 | 3.24% | ok |
| model_037 | montillet2007 | 869 | 1.01% | 869 | 1.01% | ok |
| model_038 | carpinlioglu2008 | 3211 | 3.75% | 3211 | 3.75% | ok |
| model_039 | ozahi2008 | 3136 | 3.66% | 3136 | 3.66% | ok |
| model_040 | cheng2011 | 8258 | 9.63% | 8258 | 9.63% | ok |
| model_041 | harrison2013 | 8049 | 9.39% | 8049 | 9.39% | ok |
| model_042 | erdim2015 | 424 | 0.49% | 424 | 0.49% | ok |
| model_043 | guo2017 | 16 | 0.02% | 16 | 0.02% | ok |
| model_044 | seckendorff2020 | 793 | 0.92% | 793 | 0.92% | ok |
| model_045 | cheng2021 | 553 | 0.64% | 553 | 0.64% | ok |
| model_046 | dixon2023 | 8392 | 9.79% | 8392 | 9.79% | ok |
| model_047 | reger2023 | 5625 | 6.56% | 5625 | 6.56% | ok |
| model_048 | wu2025 | 3292 | 3.84% | 3292 | 3.84% | ok |
| model_049 | xu2026 | 2338 | 2.73% | 2338 | 2.73% | ok |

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

Only $\Delta P \ge -0.1$ Pa is enforced. Violating points are zeroed; absent predictions stay absent. 8 (model × point) values rejected.

| Model | Violations | In-scope points | Affected in-scope |
|---|---:|---:|---:|
| oneill1997 | 8 | 8392 | 0.095% |

### 2.2 A-type Rules

LST/TST applied only where model and rule contexts match exactly; 40 active points and 40 neighbors, asinh scaling + covariance whitening, distance/sensitivity/flatness/uniqueness gates, worst-rule combination.

Rule/model score arrays produced: **477637**.

| Scope | Passed | Skipped (G2) | Skipped (G4) | Median $|\rho|$ | Flat-skips Σ | Flat-skips median |
|---|---:|---:|---:|---:|---:|---:|
| LST | 28 (57%) | 7 (14%) | 14 (29%) | 0.934 | 485 | 29.500 |
| TST | 31 (63%) | 4 (8%) | 14 (29%) | 0.935 | 718 | 36.500 |
| Global | 59 (60%) | 11 (11%) | 28 (29%) | 0.934 | 1203 | 31.000 |

#### Rule LST

| Model | Result | Median $|\rho|$ | Flat-skips |
|---|---|---:|---:|
| carman1937 | skipped (G4) | — | — |
| morcom1946 | passed | 0.967 | 28 (0.5%) |
| leva1949 | skipped (G2) | — | — |
| rose1949 | passed | 1.000 | 0 (0.0%) |
| ergun1952 | passed | 0.933 | 40 (0.8%) |
| wentz1963 | skipped (G2) | — | — |
| kurten1966 | passed | 0.918 | 10 (0.2%) |
| handly1968 | passed | 0.950 | 0 (0.0%) |
| mehta1969 | skipped (G2) | — | — |
| hicks1970 | passed | 0.976 | 0 (0.0%) |
| tallmadge1970 | passed | 0.932 | 31 (0.6%) |
| reichelt1972 | skipped (G4) | — | — |
| kuo1978 | passed | 0.999 | 0 (0.0%) |
| macdonald1979 | passed | 0.933 | 103 (0.2%) |
| kta1981 | passed | 0.992 | 0 (0.0%) |
| fahien1983 | skipped (G4) | — | — |
| foscolo1983 | passed | 0.923 | 105 (2.1%) |
| jones1983 | skipped (G2) | — | — |
| meyer1985 | passed | 0.905 | 14 (0.0%) |
| paterson1986 | skipped (G4) | — | — |
| comiti1989 | skipped (G4) | — | — |
| stichlmair1989 | skipped (G4) | — | — |
| watanabe1989 | passed | 0.918 | 10 (0.2%) |
| fand1990 | skipped (G4) | — | — |
| foumeny1993 | skipped (G2) | — | — |
| lee1994 | passed | 0.912 | 26 (0.5%) |
| liu1994 | skipped (G4) | — | — |
| hayes1995 | passed | 0.978 | 0 (0.0%) |
| avontuur1996 | passed | 0.935 | 47 (0.8%) |
| critoph1996 | passed | 0.996 | 0 (0.0%) |
| oneill1997 | skipped (G4) | — | — |
| raichura1999 | passed | 0.992 | 0 (0.0%) |
| eisfeld2001 | skipped (G4) | — | — |
| yu2002 | skipped (G2) | — | — |
| felice2004 | passed | 0.992 | 0 (0.0%) |
| nemec2005 | passed | 0.965 | 3 (0.1%) |
| montillet2007 | skipped (G4) | — | — |
| carpinlioglu2008 | passed | 0.975 | 0 (0.0%) |
| ozahi2008 | passed | 0.983 | 0 (0.0%) |
| cheng2011 | skipped (G4) | — | — |
| harrison2013 | skipped (G4) | — | — |
| erdim2015 | passed | 0.994 | 0 (0.0%) |
| guo2017 | skipped (G2) | — | — |
| seckendorff2020 | passed | 0.987 | 0 (0.0%) |
| cheng2021 | passed | 0.987 | 0 (0.0%) |
| dixon2023 | skipped (G4) | — | — |
| reger2023 | passed | 0.962 | 0 (0.0%) |
| wu2025 | passed | 0.969 | 68 (3.5%) |
| xu2026 | passed | 0.993 | 0 (0.0%) |

#### Rule TST

| Model | Result | Median $|\rho|$ | Flat-skips |
|---|---|---:|---:|
| carman1937 | skipped (G4) | — | — |
| morcom1946 | passed | 0.967 | 31 (0.5%) |
| leva1949 | skipped (G2) | — | — |
| rose1949 | passed | 1.000 | 0 (0.0%) |
| ergun1952 | passed | 0.936 | 42 (0.6%) |
| wentz1963 | passed | 0.876 | 0 (0.0%) |
| kurten1966 | passed | 0.912 | 12 (0.2%) |
| handly1968 | passed | 0.928 | 0 (0.0%) |
| mehta1969 | skipped (G2) | — | — |
| hicks1970 | passed | 0.966 | 0 (0.0%) |
| tallmadge1970 | passed | 0.927 | 47 (0.6%) |
| reichelt1972 | skipped (G4) | — | — |
| kuo1978 | passed | 0.999 | 0 (0.0%) |
| macdonald1979 | passed | 0.931 | 261 (0.4%) |
| kta1981 | passed | 0.992 | 0 (0.0%) |
| fahien1983 | skipped (G4) | — | — |
| foscolo1983 | passed | 0.914 | 149 (2.0%) |
| jones1983 | passed | 0.990 | 0 (0.0%) |
| meyer1985 | passed | 0.905 | 13 (0.0%) |
| paterson1986 | skipped (G4) | — | — |
| comiti1989 | skipped (G4) | — | — |
| stichlmair1989 | skipped (G4) | — | — |
| watanabe1989 | passed | 0.912 | 12 (0.2%) |
| fand1990 | skipped (G4) | — | — |
| foumeny1993 | skipped (G2) | — | — |
| lee1994 | passed | 0.900 | 29 (0.3%) |
| liu1994 | skipped (G4) | — | — |
| hayes1995 | passed | 0.992 | 0 (0.0%) |
| avontuur1996 | passed | 0.933 | 58 (0.7%) |
| critoph1996 | passed | 0.996 | 0 (0.0%) |
| oneill1997 | skipped (G4) | — | — |
| raichura1999 | passed | 0.996 | 0 (0.0%) |
| eisfeld2001 | skipped (G4) | — | — |
| yu2002 | passed | 0.996 | 0 (0.0%) |
| felice2004 | passed | 0.991 | 0 (0.0%) |
| nemec2005 | passed | 0.966 | 3 (0.1%) |
| montillet2007 | skipped (G4) | — | — |
| carpinlioglu2008 | passed | 0.952 | 0 (0.0%) |
| ozahi2008 | passed | 0.961 | 0 (0.0%) |
| cheng2011 | skipped (G4) | — | — |
| harrison2013 | skipped (G4) | — | — |
| erdim2015 | passed | 0.995 | 0 (0.0%) |
| guo2017 | skipped (G2) | — | — |
| seckendorff2020 | passed | 0.987 | 0 (0.0%) |
| cheng2021 | passed | 0.991 | 0 (0.0%) |
| dixon2023 | skipped (G4) | — | — |
| reger2023 | passed | 0.957 | 0 (0.0%) |
| wu2025 | passed | 0.970 | 61 (1.9%) |
| xu2026 | passed | 0.993 | 0 (0.0%) |

`Median |ρ|` — local monotonicity: Spearman rank correlation between the rule input and the model output over the 40 nearest neighbors of each point (asinh-scaled, whitened context space). A rule is applied to a model only if its sensitivity exceeds the noise floor $\theta=0.128$ (expected $|\rho|$ under independence); points with $|\rho|$ above the noise floor but in the wrong direction are penalized, weak positive trends are not. `Flat-skips` — positions exempted from scoring because the local output variation lies below the $\Delta P$ noise floor (no usable $\rho$ evidence); they are treated as neutral, not a penalty. Flat-skips medians are calculated among non-zero values only; flat-skip percentages are relative to the in-range scored positions of the same rule-model pair. skipped (G2): insufficient in-range samples or failed global gates; skipped (G4): model context does not match the rule context; failed (G1): non-finite context features. A model affected by several rules takes the worst rule score.

### 2.5 Global Model Scores

Coverage: fraction of in-scope considered points with $v_\mathrm{phys}\ge\tau$; in-scope non-finite predictions fail. Experimental accuracy: dataset-balanced weighted median of $1-|y-\hat y|/\max(|y|,5\,\mathrm{Pa})$ over independent in-scope corpus rows; non-finite predictions score 0. Models without scored evidence take $v_\mathrm{exp}^{(m)}=0.500$: the fallback value, since experimental data occupy 3.3% of the design space (share of $3^6$ equal-population cells over the considered design space holding at least one data row), below the 20% threshold.

| Model | Design points in scope | Failed points in scope | $v_\mathrm{cov}$ | Exp/CFD points in scope | $v_\mathrm{exp}^{(m)}$ |
|---|---:|---:|---:|---:|---:|
| carman1937 | 8569 | 0 | 1.000 | 2107 | 0.556 |
| morcom1946 | 6164 | 0 | 1.000 | 1336 | 0.547 |
| leva1949 | 8524 | 0 | 1.000 | 2121 | 0.000 |
| rose1949 | 50951 | 0 | 1.000 | 1798 | -42.914 |
| ergun1952 | 7003 | 0 | 1.000 | 177 | 0.792 |
| wentz1963 | 1535 | 0 | 1.000 | 0 | 0.500 |
| kurten1966 | 8064 | 0 | 1.000 | 2066 | 0.531 |
| handly1968 | 16490 | 0 | 1.000 | 1190 | 0.586 |
| mehta1969 | 21 | 0 | 1.000 | 0 | 0.500 |
| hicks1970 | 4634 | 0 | 1.000 | 1227 | -4692.347 |
| tallmadge1970 | 8586 | 0 | 1.000 | 2148 | 0.477 |
| reichelt1972 | 25681 | 0 | 1.000 | 2121 | 0.478 |
| kuo1978 | 1216 | 0 | 1.000 | 8 | 0.456 |
| macdonald1979 | 65212 | 0 | 1.000 | 2207 | 0.341 |
| kta1981 | 1382 | 0 | 1.000 | 423 | 0.878 |
| fahien1983 | 8586 | 0 | 1.000 | 2148 | 0.484 |
| foscolo1983 | 7578 | 0 | 1.000 | 1376 | 0.407 |
| jones1983 | 122 | 0 | 1.000 | 1 | 0.921 |
| meyer1985 | 73203 | 0 | 1.000 | 2201 | 0.410 |
| paterson1986 | 678 | 0 | 1.000 | 1781 | 0.490 |
| comiti1989 | 2929 | 0 | 1.000 | 345 | -5.128 |
| stichlmair1989 | 7549 | 1388 | 0.816 | 0 | 0.500 |
| watanabe1989 | 8064 | 0 | 1.000 | 2066 | 0.531 |
| fand1990 | 2434 | 0 | 1.000 | 165 | 0.352 |
| foumeny1993 | 11 | 0 | 1.000 | 0 | 0.500 |
| lee1994 | 8586 | 0 | 1.000 | 2148 | 0.271 |
| liu1994 | 7245 | 0 | 1.000 | 1951 | 0.004 |
| hayes1995 | 1259 | 0 | 1.000 | 1269 | -49.423 |
| avontuur1996 | 8159 | 0 | 1.000 | 2055 | 0.581 |
| critoph1996 | 761 | 0 | 1.000 | 0 | 0.500 |
| oneill1997 | 8392 | 8 | 0.999 | 1390 | 0.682 |
| raichura1999 | 314 | 0 | 1.000 | 1191 | -3.262 |
| eisfeld2001 | 34291 | 0 | 1.000 | 2151 | 0.547 |
| yu2002 | 62 | 0 | 1.000 | 0 | 0.500 |
| felice2004 | 422 | 0 | 1.000 | 89 | 0.364 |
| nemec2005 | 2775 | 0 | 1.000 | 653 | -0.407 |
| montillet2007 | 869 | 0 | 1.000 | 254 | 0.227 |
| carpinlioglu2008 | 3211 | 0 | 1.000 | 9 | 0.679 |
| ozahi2008 | 3136 | 0 | 1.000 | 52 | 0.640 |
| cheng2011 | 8258 | 0 | 1.000 | 2096 | 0.564 |
| harrison2013 | 8049 | 0 | 1.000 | 797 | 0.884 |
| erdim2015 | 424 | 0 | 1.000 | 12 | 0.473 |
| guo2017 | 16 | 0 | 1.000 | 41 | -4.765 |
| seckendorff2020 | 793 | 0 | 1.000 | 0 | 0.500 |
| cheng2021 | 553 | 0 | 1.000 | 45 | 0.973 |
| dixon2023 | 8392 | 0 | 1.000 | 1999 | 0.538 |
| reger2023 | 5625 | 0 | 1.000 | 1664 | 0.495 |
| wu2025 | 3292 | 0 | 1.000 | 1888 | 0.210 |
| xu2026 | 2338 | 0 | 1.000 | 0 | 0.500 |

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

**11** champions selected; **38770/85737** considered points have a champion (45.2%).

| Champion | Points | Share of covered |
|---|---:|---:|
| eisfeld2001 | 13360 | 34.5% |
| handly1968 | 11137 | 28.7% |
| harrison2013 | 7935 | 20.5% |
| carpinlioglu2008 | 2864 | 7.4% |
| xu2026 | 1927 | 5.0% |
| cheng2021 | 553 | 1.4% |
| critoph1996 | 457 | 1.2% |
| oneill1997 | 286 | 0.7% |
| *Other champions with shares <0.5%* | 251 | 0.6% |

![Validity distribution](report_images/validity_histogram.png)

Coverage per input parameter over the considered design space. Bars are equal-count deciles, so their widths reflect the sampling density: log-scaled parameters ($L$, $D_p$, $U_s$) produce narrow bars bunched at the low end and a wide upper-tail bar under linear axes; duplicate quantile edges (parameter plateaus) are merged into wider bars.

![Coverage profiles](report_images/coverage_profiles.png)

## 3. Gap Detection

Blind iff champion ΔP is absent or final validity $S_i<0.5$. Considered points: 85737; blind: 46967 (54.8%).

### 3.1 Blind-Spot Rules

| Size   | Confidence   | Blind Spot Ranges                                                                                        | Absolute Envelope                                             |
|:-------|:-------------|:---------------------------------------------------------------------------------------------------------|:--------------------------------------------------------------|
| 21.3%  | 94.1%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.399$ AND $\varepsilon ≤ 0.52$                                        | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 14.5%  | 99.9%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.4$ AND $U_s ≤ 0.0547$                                                | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 10.7%  | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.4$ AND $\varepsilon ≤ 0.573$ AND $U_s ≤ 0.0874$                      | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 10.6%  | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.64$                                                                  | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 9.8%   | 99.8%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.4$ AND $\varepsilon ≤ 0.521$ AND $U_s ≤ 0.174$                       | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 9.1%   | 75.3%        | $\phi_s > 0.578$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.57$ AND $\varepsilon ≤ 0.64$                    | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 7.8%   | 99.2%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.573$ AND $U_s ≤ 0.0874$                                              | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 7.8%   | 98.8%        | $\phi_s ≤ 0.661$ AND $\varepsilon > 0.521$ AND $U_s ≤ 0.174$                                             | L ∈ [0.10, 10.00] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm |
| 6.7%   | 97.1%        | $\phi_s > 0.661$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.521$ AND $U_s ≤ 0.174$                          | L ∈ [0.10, 9.99] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm  |
| 5.1%   | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.56$ AND $L/D ≤ 1.46$                                                 | L ∈ [0.10, 7.13] m; D ∈ [0.07, 5.00] m; D_p ∈ [2.0, 50.0] mm  |
| 5.0%   | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.4$ AND $\varepsilon ≤ 0.564$ AND $U_s ≤ 0.174$ AND $D_p/D ≤ 0.00726$ | L ∈ [0.35, 10.00] m; D ∈ [0.28, 5.00] m; D_p ∈ [2.0, 34.9] mm |
| 4.6%   | 87.6%        | $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.399$ AND $U_s ≤ 0.582$                                               | L ∈ [0.11, 9.99] m; D ∈ [0.05, 4.99] m; D_p ∈ [2.0, 50.0] mm  |
| 4.1%   | 99.7%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.564$ AND $U_s ≤ 0.174$ AND $D_p/D ≤ 0.00726$                         | L ∈ [0.36, 10.00] m; D ∈ [0.29, 5.00] m; D_p ∈ [2.0, 36.1] mm |
| 3.5%   | 86.5%        | $\phi_s > 0.578$ AND $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.56$ AND $U_s ≤ 0.563$ AND $L/D ≤ 1.46$          | L ∈ [0.10, 7.22] m; D ∈ [0.08, 5.00] m; D_p ∈ [2.0, 50.0] mm  |
| 3.2%   | 91.8%        | $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.4$ AND $U_s ≤ 0.174$                                                 | L ∈ [0.12, 9.99] m; D ∈ [0.05, 4.99] m; D_p ∈ [2.0, 50.0] mm  |
| 3.2%   | 100.0%       | $\phi_s ≤ 0.578$ AND $\varepsilon > 0.57$ AND $\varepsilon ≤ 0.64$                                       | L ∈ [0.10, 9.99] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm  |
| 3.2%   | 83.3%        | $\phi_s > 0.69$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.52$ AND $\varepsilon ≤ 0.57$                     | L ∈ [0.11, 9.99] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm  |
| 3.2%   | 94.0%        | $\phi_s > 0.582$ AND $\phi_s ≤ 0.69$ AND $\varepsilon > 0.52$ AND $\varepsilon ≤ 0.57$                   | L ∈ [0.11, 9.98] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm  |
| 2.4%   | 84.7%        | $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.399$ AND $U_s > 0.582$                                               | L ∈ [0.10, 9.99] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 50.0] mm  |
| 2.4%   | 97.9%        | $\phi_s ≤ 0.582$ AND $\varepsilon > 0.52$ AND $\varepsilon ≤ 0.57$                                       | L ∈ [0.11, 9.99] m; D ∈ [0.05, 5.00] m; D_p ∈ [2.0, 49.9] mm  |
| 1.9%   | 87.9%        | $\phi_s ≤ 0.578$ AND $\varepsilon ≤ 0.56$ AND $L/D ≤ 1.46$                                               | L ∈ [0.10, 7.13] m; D ∈ [0.08, 5.00] m; D_p ∈ [2.0, 49.9] mm  |


**m=19 refinement continues**: A-rule Δ0.20pp.

