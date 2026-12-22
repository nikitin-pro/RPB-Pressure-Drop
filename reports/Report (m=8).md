# Refinement iteration m=8

## 1. Dataset Generation — Sobol m=8

- Sampled Sobol points: **256** ($m=8$, seed 20260928).
- Considered space $|\mathcal I|_\mathrm{cons}$ after $D,L,D_p$ manufacturability bounds: **39** (15.2%).
- Bounds: $D=[0.05, 5.0]$ m, $L=[0.1, 10.0]$ m, $D_p=[2.0, 50.0]$ mm; sampled ratios remain $L/D$ and $D_p/D$.
- Reference gas: $\rho=1.177$ kg/m³, $\mu=1.823e-05$ Pa·s.
- Legacy-only arguments fixed to dry defaults: $\varepsilon_L=U_L=R_{L/G}=0$, water at 25 °C, $\sigma_p=0.055$ N/m. These are call compatibility defaults, not sampled dimensions.
- Predicted $\Delta P$ includes the isothermal compressible-flow correction; measured data are not corrected again.
- Registered/evaluated source models: **49**; unresolved: **0**.

| ID | Model | Finite points | Finite coverage | Claimed in-scope points | In-scope coverage | Status |
|---|---|---:|---:|---:|---:|---|
| model_001 | carman1937 | 2 | 5.13% | 2 | 5.13% | ok |
| model_002 | morcom1946 | 2 | 5.13% | 2 | 5.13% | ok |
| model_003 | leva1949 | 2 | 5.13% | 2 | 5.13% | ok |
| model_004 | rose1949 | 17 | 43.59% | 17 | 43.59% | ok |
| model_005 | ergun1952 | 2 | 5.13% | 2 | 5.13% | ok |
| model_006 | wentz1963 | 0 | 0.00% | 0 | 0.00% | ok |
| model_007 | kurten1966 | 2 | 5.13% | 2 | 5.13% | ok |
| model_008 | handly1968 | 6 | 15.38% | 6 | 15.38% | ok |
| model_009 | mehta1969 | 0 | 0.00% | 0 | 0.00% | ok |
| model_010 | hicks1970 | 0 | 0.00% | 0 | 0.00% | ok |
| model_011 | tallmadge1970 | 2 | 5.13% | 2 | 5.13% | ok |
| model_012 | reichelt1972 | 12 | 30.77% | 12 | 30.77% | ok |
| model_013 | kuo1978 | 1 | 2.56% | 1 | 2.56% | ok |
| model_014 | macdonald1979 | 30 | 76.92% | 30 | 76.92% | ok |
| model_015 | kta1981 | 0 | 0.00% | 0 | 0.00% | ok |
| model_016 | fahien1983 | 2 | 5.13% | 2 | 5.13% | ok |
| model_017 | foscolo1983 | 2 | 5.13% | 2 | 5.13% | ok |
| model_018 | jones1983 | 0 | 0.00% | 0 | 0.00% | ok |
| model_019 | meyer1985 | 35 | 89.74% | 35 | 89.74% | ok |
| model_020 | paterson1986 | 0 | 0.00% | 0 | 0.00% | ok |
| model_021 | comiti1989 | 1 | 2.56% | 1 | 2.56% | ok |
| model_022 | stichlmair1989 | 3 | 7.69% | 3 | 7.69% | ok |
| model_023 | watanabe1989 | 2 | 5.13% | 2 | 5.13% | ok |
| model_024 | fand1990 | 1 | 2.56% | 1 | 2.56% | ok |
| model_025 | foumeny1993 | 0 | 0.00% | 0 | 0.00% | ok |
| model_026 | lee1994 | 2 | 5.13% | 2 | 5.13% | ok |
| model_027 | liu1994 | 2 | 5.13% | 2 | 5.13% | ok |
| model_028 | hayes1995 | 1 | 2.56% | 1 | 2.56% | ok |
| model_029 | avontuur1996 | 2 | 5.13% | 2 | 5.13% | ok |
| model_030 | critoph1996 | 0 | 0.00% | 0 | 0.00% | ok |
| model_031 | oneill1997 | 2 | 5.13% | 2 | 5.13% | ok |
| model_032 | raichura1999 | 1 | 2.56% | 1 | 2.56% | ok |
| model_033 | eisfeld2001 | 14 | 35.90% | 14 | 35.90% | ok |
| model_034 | yu2002 | 0 | 0.00% | 0 | 0.00% | ok |
| model_035 | felice2004 | 0 | 0.00% | 0 | 0.00% | ok |
| model_036 | nemec2005 | 1 | 2.56% | 1 | 2.56% | ok |
| model_037 | montillet2007 | 0 | 0.00% | 0 | 0.00% | ok |
| model_038 | carpinlioglu2008 | 2 | 5.13% | 2 | 5.13% | ok |
| model_039 | ozahi2008 | 2 | 5.13% | 2 | 5.13% | ok |
| model_040 | cheng2011 | 2 | 5.13% | 2 | 5.13% | ok |
| model_041 | harrison2013 | 2 | 5.13% | 2 | 5.13% | ok |
| model_042 | erdim2015 | 0 | 0.00% | 0 | 0.00% | ok |
| model_043 | guo2017 | 0 | 0.00% | 0 | 0.00% | ok |
| model_044 | seckendorff2020 | 0 | 0.00% | 0 | 0.00% | ok |
| model_045 | cheng2021 | 0 | 0.00% | 0 | 0.00% | ok |
| model_046 | dixon2023 | 2 | 5.13% | 2 | 5.13% | ok |
| model_047 | reger2023 | 1 | 2.56% | 1 | 2.56% | ok |
| model_048 | wu2025 | 0 | 0.00% | 0 | 0.00% | ok |
| model_049 | xu2026 | 1 | 2.56% | 1 | 2.56% | ok |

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

Rule/model score arrays produced: **0**.

| Scope | Passed | Skipped (G2) | Skipped (G4) | Median $|\rho|$ | Flat-skips Σ | Flat-skips median |
|---|---:|---:|---:|---:|---:|---:|
| LST | 0 (0%) | 35 (71%) | 14 (29%) | — | 0 | — |
| TST | 0 (0%) | 35 (71%) | 14 (29%) | — | 0 | — |
| Global | 0 (0%) | 70 (71%) | 28 (29%) | — | 0 | — |

#### Rule LST

| Model | Result | Median $|\rho|$ | Flat-skips |
|---|---|---:|---:|
| carman1937 | skipped (G4) | — | — |
| morcom1946 | skipped (G2) | — | — |
| leva1949 | skipped (G2) | — | — |
| rose1949 | skipped (G2) | — | — |
| ergun1952 | skipped (G2) | — | — |
| wentz1963 | skipped (G2) | — | — |
| kurten1966 | skipped (G2) | — | — |
| handly1968 | skipped (G2) | — | — |
| mehta1969 | skipped (G2) | — | — |
| hicks1970 | skipped (G2) | — | — |
| tallmadge1970 | skipped (G2) | — | — |
| reichelt1972 | skipped (G4) | — | — |
| kuo1978 | skipped (G2) | — | — |
| macdonald1979 | skipped (G2) | — | — |
| kta1981 | skipped (G2) | — | — |
| fahien1983 | skipped (G4) | — | — |
| foscolo1983 | skipped (G2) | — | — |
| jones1983 | skipped (G2) | — | — |
| meyer1985 | skipped (G2) | — | — |
| paterson1986 | skipped (G4) | — | — |
| comiti1989 | skipped (G4) | — | — |
| stichlmair1989 | skipped (G4) | — | — |
| watanabe1989 | skipped (G2) | — | — |
| fand1990 | skipped (G4) | — | — |
| foumeny1993 | skipped (G2) | — | — |
| lee1994 | skipped (G2) | — | — |
| liu1994 | skipped (G4) | — | — |
| hayes1995 | skipped (G2) | — | — |
| avontuur1996 | skipped (G2) | — | — |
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
| morcom1946 | skipped (G2) | — | — |
| leva1949 | skipped (G2) | — | — |
| rose1949 | skipped (G2) | — | — |
| ergun1952 | skipped (G2) | — | — |
| wentz1963 | skipped (G2) | — | — |
| kurten1966 | skipped (G2) | — | — |
| handly1968 | skipped (G2) | — | — |
| mehta1969 | skipped (G2) | — | — |
| hicks1970 | skipped (G2) | — | — |
| tallmadge1970 | skipped (G2) | — | — |
| reichelt1972 | skipped (G4) | — | — |
| kuo1978 | skipped (G2) | — | — |
| macdonald1979 | skipped (G2) | — | — |
| kta1981 | skipped (G2) | — | — |
| fahien1983 | skipped (G4) | — | — |
| foscolo1983 | skipped (G2) | — | — |
| jones1983 | skipped (G2) | — | — |
| meyer1985 | skipped (G2) | — | — |
| paterson1986 | skipped (G4) | — | — |
| comiti1989 | skipped (G4) | — | — |
| stichlmair1989 | skipped (G4) | — | — |
| watanabe1989 | skipped (G2) | — | — |
| fand1990 | skipped (G4) | — | — |
| foumeny1993 | skipped (G2) | — | — |
| lee1994 | skipped (G2) | — | — |
| liu1994 | skipped (G4) | — | — |
| hayes1995 | skipped (G2) | — | — |
| avontuur1996 | skipped (G2) | — | — |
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

Coverage: fraction of in-scope considered points with $v_\mathrm{phys}\ge\tau$; in-scope non-finite predictions fail. Experimental accuracy: dataset-balanced weighted median of $1-|y-\hat y|/\max(|y|,5\,\mathrm{Pa})$ over independent in-scope corpus rows; non-finite predictions score 0. Models without scored evidence take $v_\mathrm{exp}^{(m)}=0.500$: the fallback value, since experimental data occupy 2.5% of the design space (share of $3^6$ equal-population cells over the considered design space holding at least one data row), below the 20% threshold.

| Model | Design points in scope | Failed points in scope | $v_\mathrm{cov}$ | Exp/CFD points in scope | $v_\mathrm{exp}^{(m)}$ |
|---|---:|---:|---:|---:|---:|
| carman1937 | 2 | 0 | 1.000 | 2107 | 0.556 |
| morcom1946 | 2 | 0 | 1.000 | 1336 | 0.547 |
| leva1949 | 2 | 0 | 1.000 | 2121 | 0.000 |
| rose1949 | 17 | 0 | 1.000 | 1798 | -42.914 |
| ergun1952 | 2 | 0 | 1.000 | 177 | 0.792 |
| wentz1963 | 0 | 0 | 1.000 | 0 | 0.500 |
| kurten1966 | 2 | 0 | 1.000 | 2066 | 0.531 |
| handly1968 | 6 | 0 | 1.000 | 1190 | 0.586 |
| mehta1969 | 0 | 0 | 1.000 | 0 | 0.500 |
| hicks1970 | 0 | 0 | 1.000 | 1227 | -4692.347 |
| tallmadge1970 | 2 | 0 | 1.000 | 2148 | 0.477 |
| reichelt1972 | 12 | 0 | 1.000 | 2121 | 0.478 |
| kuo1978 | 1 | 0 | 1.000 | 8 | 0.456 |
| macdonald1979 | 30 | 0 | 1.000 | 2207 | 0.341 |
| kta1981 | 0 | 0 | 1.000 | 423 | 0.878 |
| fahien1983 | 2 | 0 | 1.000 | 2148 | 0.484 |
| foscolo1983 | 2 | 0 | 1.000 | 1376 | 0.407 |
| jones1983 | 0 | 0 | 1.000 | 1 | 0.921 |
| meyer1985 | 35 | 0 | 1.000 | 2201 | 0.410 |
| paterson1986 | 0 | 0 | 1.000 | 1781 | 0.490 |
| comiti1989 | 1 | 0 | 1.000 | 345 | -5.128 |
| stichlmair1989 | 3 | 0 | 1.000 | 0 | 0.500 |
| watanabe1989 | 2 | 0 | 1.000 | 2066 | 0.531 |
| fand1990 | 1 | 0 | 1.000 | 165 | 0.352 |
| foumeny1993 | 0 | 0 | 1.000 | 0 | 0.500 |
| lee1994 | 2 | 0 | 1.000 | 2148 | 0.271 |
| liu1994 | 2 | 0 | 1.000 | 1951 | 0.004 |
| hayes1995 | 1 | 0 | 1.000 | 1269 | -49.423 |
| avontuur1996 | 2 | 0 | 1.000 | 2055 | 0.581 |
| critoph1996 | 0 | 0 | 1.000 | 0 | 0.500 |
| oneill1997 | 2 | 0 | 1.000 | 1390 | 0.682 |
| raichura1999 | 1 | 0 | 1.000 | 1191 | -3.262 |
| eisfeld2001 | 14 | 0 | 1.000 | 2151 | 0.547 |
| yu2002 | 0 | 0 | 1.000 | 0 | 0.500 |
| felice2004 | 0 | 0 | 1.000 | 89 | 0.364 |
| nemec2005 | 1 | 0 | 1.000 | 653 | -0.407 |
| montillet2007 | 0 | 0 | 1.000 | 254 | 0.227 |
| carpinlioglu2008 | 2 | 0 | 1.000 | 9 | 0.679 |
| ozahi2008 | 2 | 0 | 1.000 | 52 | 0.640 |
| cheng2011 | 2 | 0 | 1.000 | 2096 | 0.564 |
| harrison2013 | 2 | 0 | 1.000 | 797 | 0.884 |
| erdim2015 | 0 | 0 | 1.000 | 12 | 0.473 |
| guo2017 | 0 | 0 | 1.000 | 41 | -4.765 |
| seckendorff2020 | 0 | 0 | 1.000 | 0 | 0.500 |
| cheng2021 | 0 | 0 | 1.000 | 45 | 0.973 |
| dixon2023 | 2 | 0 | 1.000 | 1999 | 0.538 |
| reger2023 | 1 | 0 | 1.000 | 1664 | 0.495 |
| wu2025 | 0 | 0 | 1.000 | 1888 | 0.210 |
| xu2026 | 1 | 0 | 1.000 | 0 | 0.500 |

Champion–data agreement per dataset, $q=\operatorname*{median}_{e\in\mathcal{E}_{dm}}\!\left(1-\frac{|y_e-\hat y_e|}{\max(|y_e|,5\,\mathrm{Pa})}\right)$, where $\mathcal{E}_{dm}$ are the leakage-admitted in-scope points of dataset $d$ for model $m (datasets of one facility are reported separately, e.g. the nikitin2026 blower and compressor runs). One failed dataset is a single vote in the dataset-balanced $v_\mathrm{exp}^{(m)}$ and may stay hidden there; this table exposes it. "—" marks datasets with no in-scope points; "excl." marks datasets where the model is in scope but the dataset is its own fit source (leakage-excluded).

| Champion | foumeny1993a | foumeny1993b | raichura1999 | carpinlioglu2008 | cheng2011 | nikitin2026blower | nikitin2026compressor | xu2026 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| handly1968 | 0.942 | 0.922 | 0.947 | 0.602 | 0.346 | 0.532 | -2.802 | 0.166 |
| eisfeld2001 | 0.808 | 0.854 | 0.901 | 0.677 | -0.049 | 0.542 | -0.844 | 0.203 |
| stichlmair1989 | — | — | — | — | — | — | — | — |
| carpinlioglu2008 | — | — | 0.679 | excl. | — | — | — | — |
| harrison2013 | 0.866 | 0.890 | 0.947 | — | — | — | -0.475 | — |

### 2.9 Champion Selection

Highest $S_i=v_{\mathrm{phys},i}v_{\mathrm{cov}}^{(m)}v_{\mathrm{exp}}^{(m)}$ wins among $S_i\ge0.5$. Exact score ties break by $v_{\mathrm{phys},i}$, then context size, then year descending.

**5** champions selected; **19/39** considered points have a champion (48.7%).

| Champion | Points | Share of covered |
|---|---:|---:|
| handly1968 | 6 | 31.6% |
| eisfeld2001 | 6 | 31.6% |
| stichlmair1989 | 3 | 15.8% |
| carpinlioglu2008 | 2 | 10.5% |
| harrison2013 | 2 | 10.5% |

![Validity distribution](report_images/validity_histogram.png)

Coverage per input parameter over the considered design space. Bars are equal-count deciles, so their widths reflect the sampling density: log-scaled parameters ($L$, $D_p$, $U_s$) produce narrow bars bunched at the low end and a wide upper-tail bar under linear axes; duplicate quantile edges (parameter plateaus) are merged into wider bars.

![Coverage profiles](report_images/coverage_profiles.png)

## 3. Gap Detection

Blind iff champion ΔP is absent or final validity $S_i<0.5$. Considered points: 39; blind: 20 (51.3%).

### 3.1 Blind-Spot Rules

| Size   | Confidence   | Blind Spot Ranges                                           | Absolute Envelope                                            |
|:-------|:-------------|:------------------------------------------------------------|:-------------------------------------------------------------|
| 53.8%  | 95.2%        | $\phi_s ≤ 0.799$ AND $\varepsilon ≤ 0.647$ AND $U_s ≤ 3.04$ | L ∈ [0.52, 9.77] m; D ∈ [0.09, 4.81] m; D_p ∈ [2.2, 45.2] mm |


**m=8 refinement continues**: champion TV 0.196>0.02; blind Δ0.1444; blind CI halfwidth 16.300pp>0.512821pp.

