# Refinement iteration m=14

## 1. Dataset Generation — Sobol m=14

- Sampled Sobol points: **16384** ($m=14$, seed 20260928).
- Considered space $|\mathcal I|_\mathrm{cons}$ after $D,L,D_p$ manufacturability bounds: **2677** (16.3%).
- Bounds: $D=[0.05, 5.0]$ m, $L=[0.1, 10.0]$ m, $D_p=[2.0, 50.0]$ mm; sampled ratios remain $L/D$ and $D_p/D$.
- Reference gas: $\rho=1.177$ kg/m³, $\mu=1.823e-05$ Pa·s.
- Legacy-only arguments fixed to dry defaults: $\varepsilon_L=U_L=R_{L/G}=0$, water at 25 °C, $\sigma_p=0.055$ N/m. These are call compatibility defaults, not sampled dimensions.
- Predicted $\Delta P$ includes the isothermal compressible-flow correction; measured data are not corrected again.
- Registered/evaluated source models: **49**; unresolved: **0**.

| ID | Model | Finite points | Finite coverage | Claimed in-scope points | In-scope coverage | Status |
|---|---|---:|---:|---:|---:|---|
| model_001 | carman1937 | 264 | 9.86% | 264 | 9.86% | ok |
| model_002 | morcom1946 | 186 | 6.95% | 186 | 6.95% | ok |
| model_003 | leva1949 | 263 | 9.82% | 263 | 9.82% | ok |
| model_004 | rose1949 | 1590 | 59.39% | 1590 | 59.39% | ok |
| model_005 | ergun1952 | 214 | 7.99% | 214 | 7.99% | ok |
| model_006 | wentz1963 | 44 | 1.64% | 44 | 1.64% | ok |
| model_007 | kurten1966 | 247 | 9.23% | 247 | 9.23% | ok |
| model_008 | handly1968 | 521 | 19.46% | 521 | 19.46% | ok |
| model_009 | mehta1969 | 1 | 0.04% | 1 | 0.04% | ok |
| model_010 | hicks1970 | 145 | 5.42% | 145 | 5.42% | ok |
| model_011 | tallmadge1970 | 264 | 9.86% | 264 | 9.86% | ok |
| model_012 | reichelt1972 | 807 | 30.15% | 807 | 30.15% | ok |
| model_013 | kuo1978 | 34 | 1.27% | 34 | 1.27% | ok |
| model_014 | macdonald1979 | 2049 | 76.54% | 2049 | 76.54% | ok |
| model_015 | kta1981 | 44 | 1.64% | 44 | 1.64% | ok |
| model_016 | fahien1983 | 264 | 9.86% | 264 | 9.86% | ok |
| model_017 | foscolo1983 | 231 | 8.63% | 231 | 8.63% | ok |
| model_018 | jones1983 | 2 | 0.07% | 2 | 0.07% | ok |
| model_019 | meyer1985 | 2271 | 84.83% | 2271 | 84.83% | ok |
| model_020 | paterson1986 | 15 | 0.56% | 15 | 0.56% | ok |
| model_021 | comiti1989 | 92 | 3.44% | 92 | 3.44% | ok |
| model_022 | stichlmair1989 | 207 | 7.73% | 242 | 9.04% | ok |
| model_023 | watanabe1989 | 247 | 9.23% | 247 | 9.23% | ok |
| model_024 | fand1990 | 78 | 2.91% | 78 | 2.91% | ok |
| model_025 | foumeny1993 | 0 | 0.00% | 0 | 0.00% | ok |
| model_026 | lee1994 | 264 | 9.86% | 264 | 9.86% | ok |
| model_027 | liu1994 | 219 | 8.18% | 219 | 8.18% | ok |
| model_028 | hayes1995 | 43 | 1.61% | 43 | 1.61% | ok |
| model_029 | avontuur1996 | 251 | 9.38% | 251 | 9.38% | ok |
| model_030 | critoph1996 | 23 | 0.86% | 23 | 0.86% | ok |
| model_031 | oneill1997 | 257 | 9.60% | 257 | 9.60% | ok |
| model_032 | raichura1999 | 12 | 0.45% | 12 | 0.45% | ok |
| model_033 | eisfeld2001 | 1075 | 40.16% | 1075 | 40.16% | ok |
| model_034 | yu2002 | 2 | 0.07% | 2 | 0.07% | ok |
| model_035 | felice2004 | 14 | 0.52% | 14 | 0.52% | ok |
| model_036 | nemec2005 | 90 | 3.36% | 90 | 3.36% | ok |
| model_037 | montillet2007 | 24 | 0.90% | 24 | 0.90% | ok |
| model_038 | carpinlioglu2008 | 97 | 3.62% | 97 | 3.62% | ok |
| model_039 | ozahi2008 | 95 | 3.55% | 95 | 3.55% | ok |
| model_040 | cheng2011 | 253 | 9.45% | 253 | 9.45% | ok |
| model_041 | harrison2013 | 249 | 9.30% | 249 | 9.30% | ok |
| model_042 | erdim2015 | 16 | 0.60% | 16 | 0.60% | ok |
| model_043 | guo2017 | 0 | 0.00% | 0 | 0.00% | ok |
| model_044 | seckendorff2020 | 27 | 1.01% | 27 | 1.01% | ok |
| model_045 | cheng2021 | 19 | 0.71% | 19 | 0.71% | ok |
| model_046 | dixon2023 | 257 | 9.60% | 257 | 9.60% | ok |
| model_047 | reger2023 | 166 | 6.20% | 166 | 6.20% | ok |
| model_048 | wu2025 | 101 | 3.77% | 101 | 3.77% | ok |
| model_049 | xu2026 | 75 | 2.80% | 75 | 2.80% | ok |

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

Rule/model score arrays produced: **14469**.

| Scope | Passed | Skipped (G2) | Skipped (G4) | Median $|\rho|$ | Flat-skips Σ | Flat-skips median |
|---|---:|---:|---:|---:|---:|---:|
| LST | 16 (33%) | 19 (39%) | 14 (29%) | 0.924 | 0 | — |
| TST | 22 (45%) | 13 (27%) | 14 (29%) | 0.932 | 0 | — |
| Global | 38 (39%) | 32 (33%) | 28 (29%) | 0.929 | 0 | — |

#### Rule LST

| Model | Result | Median $|\rho|$ | Flat-skips |
|---|---|---:|---:|
| carman1937 | skipped (G4) | — | — |
| morcom1946 | passed | 0.948 | 0 (0.0%) |
| leva1949 | skipped (G2) | — | — |
| rose1949 | passed | 0.998 | 0 (0.0%) |
| ergun1952 | passed | 0.909 | 0 (0.0%) |
| wentz1963 | skipped (G2) | — | — |
| kurten1966 | passed | 0.897 | 0 (0.0%) |
| handly1968 | passed | 0.937 | 0 (0.0%) |
| mehta1969 | skipped (G2) | — | — |
| hicks1970 | passed | 0.901 | 0 (0.0%) |
| tallmadge1970 | passed | 0.913 | 0 (0.0%) |
| reichelt1972 | skipped (G4) | — | — |
| kuo1978 | skipped (G2) | — | — |
| macdonald1979 | passed | 0.934 | 0 (0.0%) |
| kta1981 | skipped (G2) | — | — |
| fahien1983 | skipped (G4) | — | — |
| foscolo1983 | passed | 0.898 | 0 (0.0%) |
| jones1983 | skipped (G2) | — | — |
| meyer1985 | passed | 0.910 | 0 (0.0%) |
| paterson1986 | skipped (G4) | — | — |
| comiti1989 | skipped (G4) | — | — |
| stichlmair1989 | skipped (G4) | — | — |
| watanabe1989 | passed | 0.897 | 0 (0.0%) |
| fand1990 | skipped (G4) | — | — |
| foumeny1993 | skipped (G2) | — | — |
| lee1994 | passed | 0.896 | 0 (0.0%) |
| liu1994 | skipped (G4) | — | — |
| hayes1995 | skipped (G2) | — | — |
| avontuur1996 | passed | 0.910 | 0 (0.0%) |
| critoph1996 | skipped (G2) | — | — |
| oneill1997 | skipped (G4) | — | — |
| raichura1999 | skipped (G2) | — | — |
| eisfeld2001 | skipped (G4) | — | — |
| yu2002 | skipped (G2) | — | — |
| felice2004 | skipped (G2) | — | — |
| nemec2005 | passed | 0.937 | 0 (0.0%) |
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
| reger2023 | passed | 0.944 | 0 (0.0%) |
| wu2025 | passed | 0.940 | 0 (0.0%) |
| xu2026 | skipped (G2) | — | — |

#### Rule TST

| Model | Result | Median $|\rho|$ | Flat-skips |
|---|---|---:|---:|
| carman1937 | skipped (G4) | — | — |
| morcom1946 | passed | 0.956 | 0 (0.0%) |
| leva1949 | skipped (G2) | — | — |
| rose1949 | passed | 0.998 | 0 (0.0%) |
| ergun1952 | passed | 0.925 | 0 (0.0%) |
| wentz1963 | passed | 0.866 | 0 (0.0%) |
| kurten1966 | passed | 0.899 | 0 (0.0%) |
| handly1968 | passed | 0.921 | 0 (0.0%) |
| mehta1969 | skipped (G2) | — | — |
| hicks1970 | passed | 0.911 | 0 (0.0%) |
| tallmadge1970 | passed | 0.917 | 0 (0.0%) |
| reichelt1972 | skipped (G4) | — | — |
| kuo1978 | skipped (G2) | — | — |
| macdonald1979 | passed | 0.935 | 0 (0.0%) |
| kta1981 | passed | 0.978 | 0 (0.0%) |
| fahien1983 | skipped (G4) | — | — |
| foscolo1983 | passed | 0.906 | 0 (0.0%) |
| jones1983 | skipped (G2) | — | — |
| meyer1985 | passed | 0.909 | 0 (0.0%) |
| paterson1986 | skipped (G4) | — | — |
| comiti1989 | skipped (G4) | — | — |
| stichlmair1989 | skipped (G4) | — | — |
| watanabe1989 | passed | 0.899 | 0 (0.0%) |
| fand1990 | skipped (G4) | — | — |
| foumeny1993 | skipped (G2) | — | — |
| lee1994 | passed | 0.880 | 0 (0.0%) |
| liu1994 | skipped (G4) | — | — |
| hayes1995 | passed | 0.969 | 0 (0.0%) |
| avontuur1996 | passed | 0.926 | 0 (0.0%) |
| critoph1996 | skipped (G2) | — | — |
| oneill1997 | skipped (G4) | — | — |
| raichura1999 | skipped (G2) | — | — |
| eisfeld2001 | skipped (G4) | — | — |
| yu2002 | skipped (G2) | — | — |
| felice2004 | skipped (G2) | — | — |
| nemec2005 | passed | 0.962 | 0 (0.0%) |
| montillet2007 | skipped (G4) | — | — |
| carpinlioglu2008 | passed | 0.949 | 0 (0.0%) |
| ozahi2008 | passed | 0.967 | 0 (0.0%) |
| cheng2011 | skipped (G4) | — | — |
| harrison2013 | skipped (G4) | — | — |
| erdim2015 | skipped (G2) | — | — |
| guo2017 | skipped (G2) | — | — |
| seckendorff2020 | skipped (G2) | — | — |
| cheng2021 | skipped (G2) | — | — |
| dixon2023 | skipped (G4) | — | — |
| reger2023 | passed | 0.948 | 0 (0.0%) |
| wu2025 | passed | 0.977 | 0 (0.0%) |
| xu2026 | passed | 0.991 | 0 (0.0%) |

`Median |ρ|` — local monotonicity: Spearman rank correlation between the rule input and the model output over the 40 nearest neighbors of each point (asinh-scaled, whitened context space). A rule is applied to a model only if its sensitivity exceeds the noise floor $\theta=0.128$ (expected $|\rho|$ under independence); points with $|\rho|$ above the noise floor but in the wrong direction are penalized, weak positive trends are not. `Flat-skips` — positions exempted from scoring because the local output variation lies below the $\Delta P$ noise floor (no usable $\rho$ evidence); they are treated as neutral, not a penalty. Flat-skips medians are calculated among non-zero values only; flat-skip percentages are relative to the in-range scored positions of the same rule-model pair. skipped (G2): insufficient in-range samples or failed global gates; skipped (G4): model context does not match the rule context; failed (G1): non-finite context features. A model affected by several rules takes the worst rule score.

### 2.5 Global Model Scores

Coverage: fraction of in-scope considered points with $v_\mathrm{phys}\ge\tau$; in-scope non-finite predictions fail. Experimental accuracy: dataset-balanced weighted median of $1-|y-\hat y|/\max(|y|,5\,\mathrm{Pa})$ over independent in-scope corpus rows; non-finite predictions score 0. Models without scored evidence take $v_\mathrm{exp}^{(m)}=0.500$: the fallback value, since experimental data occupy 3.3% of the design space (share of $3^6$ equal-population cells over the considered design space holding at least one data row), below the 20% threshold.

| Model | Design points in scope | Failed points in scope | $v_\mathrm{cov}$ | Exp/CFD points in scope | $v_\mathrm{exp}^{(m)}$ |
|---|---:|---:|---:|---:|---:|
| carman1937 | 264 | 0 | 1.000 | 2107 | 0.556 |
| morcom1946 | 186 | 0 | 1.000 | 1336 | 0.547 |
| leva1949 | 263 | 0 | 1.000 | 2121 | 0.000 |
| rose1949 | 1590 | 0 | 1.000 | 1798 | -42.914 |
| ergun1952 | 214 | 0 | 1.000 | 177 | 0.792 |
| wentz1963 | 44 | 0 | 1.000 | 0 | 0.500 |
| kurten1966 | 247 | 0 | 1.000 | 2066 | 0.531 |
| handly1968 | 521 | 0 | 1.000 | 1190 | 0.586 |
| mehta1969 | 1 | 0 | 1.000 | 0 | 0.500 |
| hicks1970 | 145 | 0 | 1.000 | 1227 | -4692.347 |
| tallmadge1970 | 264 | 0 | 1.000 | 2148 | 0.477 |
| reichelt1972 | 807 | 0 | 1.000 | 2121 | 0.478 |
| kuo1978 | 34 | 0 | 1.000 | 8 | 0.456 |
| macdonald1979 | 2049 | 0 | 1.000 | 2207 | 0.341 |
| kta1981 | 44 | 0 | 1.000 | 423 | 0.878 |
| fahien1983 | 264 | 0 | 1.000 | 2148 | 0.484 |
| foscolo1983 | 231 | 0 | 1.000 | 1376 | 0.407 |
| jones1983 | 2 | 0 | 1.000 | 1 | 0.921 |
| meyer1985 | 2271 | 0 | 1.000 | 2201 | 0.410 |
| paterson1986 | 15 | 0 | 1.000 | 1781 | 0.490 |
| comiti1989 | 92 | 0 | 1.000 | 345 | -5.128 |
| stichlmair1989 | 242 | 35 | 0.855 | 0 | 0.500 |
| watanabe1989 | 247 | 0 | 1.000 | 2066 | 0.531 |
| fand1990 | 78 | 0 | 1.000 | 165 | 0.352 |
| foumeny1993 | 0 | 0 | 1.000 | 0 | 0.500 |
| lee1994 | 264 | 0 | 1.000 | 2148 | 0.271 |
| liu1994 | 219 | 0 | 1.000 | 1951 | 0.004 |
| hayes1995 | 43 | 0 | 1.000 | 1269 | -49.423 |
| avontuur1996 | 251 | 0 | 1.000 | 2055 | 0.581 |
| critoph1996 | 23 | 0 | 1.000 | 0 | 0.500 |
| oneill1997 | 257 | 0 | 1.000 | 1390 | 0.682 |
| raichura1999 | 12 | 0 | 1.000 | 1191 | -3.262 |
| eisfeld2001 | 1075 | 0 | 1.000 | 2151 | 0.547 |
| yu2002 | 2 | 0 | 1.000 | 0 | 0.500 |
| felice2004 | 14 | 0 | 1.000 | 89 | 0.364 |
| nemec2005 | 90 | 0 | 1.000 | 653 | -0.407 |
| montillet2007 | 24 | 0 | 1.000 | 254 | 0.227 |
| carpinlioglu2008 | 97 | 0 | 1.000 | 9 | 0.679 |
| ozahi2008 | 95 | 0 | 1.000 | 52 | 0.640 |
| cheng2011 | 253 | 0 | 1.000 | 2096 | 0.564 |
| harrison2013 | 249 | 0 | 1.000 | 797 | 0.884 |
| erdim2015 | 16 | 0 | 1.000 | 12 | 0.473 |
| guo2017 | 0 | 0 | 1.000 | 41 | -4.765 |
| seckendorff2020 | 27 | 0 | 1.000 | 0 | 0.500 |
| cheng2021 | 19 | 0 | 1.000 | 45 | 0.973 |
| dixon2023 | 257 | 0 | 1.000 | 1999 | 0.538 |
| reger2023 | 166 | 0 | 1.000 | 1664 | 0.495 |
| wu2025 | 101 | 0 | 1.000 | 1888 | 0.210 |
| xu2026 | 75 | 0 | 1.000 | 0 | 0.500 |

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

**11** champions selected; **1222/2677** considered points have a champion (45.6%).

| Champion | Points | Share of covered |
|---|---:|---:|
| eisfeld2001 | 419 | 34.3% |
| handly1968 | 364 | 29.8% |
| harrison2013 | 247 | 20.2% |
| carpinlioglu2008 | 89 | 7.3% |
| xu2026 | 59 | 4.8% |
| cheng2021 | 19 | 1.6% |
| critoph1996 | 13 | 1.1% |
| oneill1997 | 7 | 0.6% |
| *Other champions with shares <0.5%* | 5 | 0.4% |

![Validity distribution](report_images/validity_histogram.png)

Coverage per input parameter over the considered design space. Bars are equal-count deciles, so their widths reflect the sampling density: log-scaled parameters ($L$, $D_p$, $U_s$) produce narrow bars bunched at the low end and a wide upper-tail bar under linear axes; duplicate quantile edges (parameter plateaus) are merged into wider bars.

![Coverage profiles](report_images/coverage_profiles.png)

## 3. Gap Detection

Blind iff champion ΔP is absent or final validity $S_i<0.5$. Considered points: 2677; blind: 1455 (54.4%).

### 3.1 Blind-Spot Rules

| Size   | Confidence   | Blind Spot Ranges                                                                                          | Absolute Envelope                                             |
|:-------|:-------------|:-----------------------------------------------------------------------------------------------------------|:--------------------------------------------------------------|
| 19.3%  | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.387$ AND $U_s ≤ 0.086$                                                 | L ∈ [0.11, 10.00] m; D ∈ [0.06, 4.93] m; D_p ∈ [2.0, 49.7] mm |
| 10.8%  | 99.3%        | $\phi_s ≤ 0.693$ AND $\varepsilon ≤ 0.59$ AND $U_s ≤ 0.282$ AND $L/D ≤ 6.15$                               | L ∈ [0.13, 9.99] m; D ∈ [0.06, 4.91] m; D_p ∈ [2.2, 49.6] mm  |
| 10.2%  | 86.9%        | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.399$ AND $\varepsilon ≤ 0.524$ AND $U_s > 0.282$                       | L ∈ [0.11, 9.78] m; D ∈ [0.06, 4.96] m; D_p ∈ [2.0, 48.9] mm  |
| 6.4%   | 94.2%        | $\phi_s > 0.693$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.509$ AND $U_s ≤ 0.282$                            | L ∈ [0.16, 9.77] m; D ∈ [0.06, 4.93] m; D_p ∈ [2.0, 48.6] mm  |
| 5.2%   | 98.6%        | $\phi_s > 0.693$ AND $\phi_s ≤ 0.8$ AND $U_s ≤ 0.282$ AND $D_p/D ≤ 0.00985$                                | L ∈ [0.43, 9.84] m; D ∈ [0.23, 4.98] m; D_p ∈ [2.0, 41.3] mm  |
| 5.2%   | 96.4%        | $\phi_s > 0.693$ AND $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.509$ AND $U_s ≤ 0.282$                            | L ∈ [0.11, 9.98] m; D ∈ [0.07, 4.98] m; D_p ∈ [2.0, 49.2] mm  |
| 4.9%   | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.64$ AND $U_s > 0.282$                                                  | L ∈ [0.19, 9.99] m; D ∈ [0.05, 4.77] m; D_p ∈ [2.1, 49.7] mm  |
| 3.5%   | 100.0%       | $\phi_s ≤ 0.693$ AND $\varepsilon > 0.642$ AND $U_s ≤ 0.282$                                               | L ∈ [0.20, 10.00] m; D ∈ [0.07, 4.88] m; D_p ∈ [2.2, 49.7] mm |
| 3.1%   | 95.2%        | $\phi_s ≤ 0.693$ AND $\varepsilon > 0.59$ AND $\varepsilon ≤ 0.642$ AND $U_s ≤ 0.282$                      | L ∈ [0.18, 9.77] m; D ∈ [0.08, 4.38] m; D_p ∈ [2.3, 49.7] mm  |
| 3.0%   | 98.8%        | $\phi_s ≤ 0.693$ AND $\varepsilon ≤ 0.59$ AND $U_s ≤ 0.282$ AND $L/D > 6.15$                               | L ∈ [0.49, 9.96] m; D ∈ [0.06, 1.43] m; D_p ∈ [2.1, 48.9] mm  |
| 2.4%   | 98.4%        | $\phi_s ≤ 0.578$ AND $\varepsilon > 0.524$ AND $\varepsilon ≤ 0.64$ AND $U_s > 0.282$                      | L ∈ [0.24, 9.55] m; D ∈ [0.11, 4.78] m; D_p ∈ [2.2, 49.0] mm  |
| 2.2%   | 100.0%       | $\phi_s ≤ 0.8$ AND $\varepsilon > 0.557$ AND $U_s > 0.282$ AND $L/D ≤ 1.45$                                | L ∈ [0.29, 6.44] m; D ∈ [0.25, 4.93] m; D_p ∈ [2.3, 47.9] mm  |
| 2.1%   | 87.7%        | $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.399$ AND $U_s > 0.739$                                                 | L ∈ [0.18, 9.99] m; D ∈ [0.08, 4.96] m; D_p ∈ [2.2, 49.8] mm  |
| 1.7%   | 93.5%        | $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.387$ AND $U_s ≤ 0.086$                                                 | L ∈ [0.31, 9.96] m; D ∈ [0.06, 4.86] m; D_p ∈ [2.4, 47.3] mm  |
| 1.5%   | 72.5%        | $\phi_s > 0.578$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.57$ AND $\varepsilon ≤ 0.64$ AND $U_s > 1.75$     | L ∈ [0.26, 9.52] m; D ∈ [0.05, 4.93] m; D_p ∈ [2.1, 48.9] mm  |
| 1.4%   | 57.9%        | $\phi_s > 0.688$ AND $\phi_s ≤ 0.8$ AND $\varepsilon > 0.524$ AND $\varepsilon ≤ 0.57$ AND $U_s > 0.282$   | L ∈ [0.12, 8.90] m; D ∈ [0.07, 4.99] m; D_p ∈ [2.4, 49.8] mm  |
| 1.3%   | 85.7%        | $\phi_s > 0.578$ AND $\phi_s ≤ 0.688$ AND $\varepsilon > 0.524$ AND $\varepsilon ≤ 0.57$ AND $U_s > 0.282$ | L ∈ [0.11, 9.21] m; D ∈ [0.05, 4.64] m; D_p ∈ [2.3, 47.6] mm  |
| 1.3%   | 58.8%        | $\phi_s ≤ 0.622$ AND $\varepsilon ≤ 0.557$ AND $U_s > 0.282$ AND $L/D ≤ 1.45$                              | L ∈ [0.11, 6.72] m; D ∈ [0.09, 4.96] m; D_p ∈ [2.6, 48.3] mm  |
| 1.2%   | 71.9%        | $\phi_s ≤ 0.8$ AND $\varepsilon ≤ 0.399$ AND $U_s > 0.282$ AND $U_s ≤ 0.739$                               | L ∈ [0.19, 9.77] m; D ∈ [0.07, 4.29] m; D_p ∈ [2.1, 40.3] mm  |


**m=14 refinement continues**: A-rule Δ1.31pp; blind CI halfwidth 1.900pp>0.543519pp.

