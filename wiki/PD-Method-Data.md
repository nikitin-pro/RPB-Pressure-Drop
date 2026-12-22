# Method: Experimental and Simulation Data

Advanced counterpart of [Experimental and CFD Data](PD-Exp-CFD-Data). Self-contained mathematical treatment; links lead to other Method pages only.

## External data validity

After acceptance, experimental and CFD data are indistinguishable and are both addressed as experimental data. Validity is estimated on two levels: a dataset-level trust score $`v_E`$ and a point-level vote unit $`v_e`$ used as the training weight:

```math
v_E = \underbrace{v_{\text{synth},E}\, v_{\text{complete},E}\, v_{\text{plot},E}\, v_{\text{instr},E}}_{\text{native dataset-level}} \cdot \underbrace{v_{\text{consistency},E}}_{\text{aggregated from point-level}}, \qquad v_e = v_E \cdot v_{\text{density},e}.
```

The factors are independent and assessed before admission.

**Synthetic.** $`v_\text{synth}=R^2`$ for data recovered from smooth fits.

**Completeness.** $`v_\text{complete}=\max(1-\sum\text{Penalties},\,0.1)`$, aggregating penalties for assumptions/derivations used to fill missing parameters.

**Plot digitization.** $`v_\text{plot}=\max(1-\sum\text{Penalties},\,0.1)`$ for non-tabulated data.

| Condition | Penalty |
|---|---|
| *Completeness* | |
| Sphericity not reported (estimated from shape) | 0.2 |
| Void fraction not reported (estimated from shape) | $`\max(0.3,\,6D_p/D)`$ |
| *Plot* | |
| Low-resolution / blurry scan | 0.15 |
| Overlapping data symbols | 0.2 |

**Instrumentation.** Provenance-based. For experiments, a sensor-class tier:

- $`v_\text{instr}=1`$ — calibrated lab sensors;
- $`v_\text{instr}=0.8`$ — general industrial sensors;
- $`v_\text{instr}=0.5`$ — unstated measurement techniques.

When instrumental uncertainty $`\sigma_{e,j}`$ is stated, the tier is refined:

```math
v_\text{instr}=\text{clamp}\!\left[\min_j\frac{\sigma_{\text{repro},j}}{\sigma_{e,j}},\ 0.5,\ \text{tier}\right],
```

with $`\sigma_\text{repro}`$ a one-standard-deviation reproducibility floor. For CFD, instrumentation scores demonstrated validation quality from the worst reported relative validation error $`\epsilon_\text{val}\,[\%]`$:

```math
v_\text{instr}=\text{clamp}\!\left[\left(1-\sqrt{\epsilon_\text{val}/235}\right)^2,\ 0.5,\ 1\right],
```

giving $`0.5`$ when the error exceeds 20% or is unreported. The constant 235 and decay shape are heuristic choices tuned for dry packed beds.

**Consistency.** Point-level, aggregated to the dataset as a median $`v_{\psi,E}=\text{median}_{e\in E}(v_{\psi,e})`$ over cross-checks $`\psi`$ of physically redundant pairs (e.g. $`G_v=U_s A_\text{cs}`$):

```math
v_\text{consistency}=e^{-(\epsilon_\text{check}/\sigma_\text{check})^2}, \qquad \epsilon_\text{check}=\text{median}_e\frac{|U_{s,e}-G_{v,e}/A_\text{cs}|}{\max(U_{s,e},\,G_{v,e}/A_\text{cs})},
```

```math
\sigma_\text{check}=\sqrt{\sigma_{\text{repro},U_s}^2+\sigma_{\text{repro},G_v}^2}\approx 0.014.
```

A ~1.4% relative discrepancy scores $`e^{-1}`$; an unperformable check (single-sided pair, unreported $`A_\text{cs}`$, or common upstream source) contributes 1.0.

**Density.** Dynamically computed from the corpus; local support of point $`e`$ by neighboring points from other rigs/CFD studies, saturating at two independent supporters:

```math
v_{\text{density},e}=\min\!\left(\frac{\ln(|\mathcal{E}|_{\text{indep},e}+2)}{\ln 4},\,1\right), \qquad |\mathcal{E}|_{\text{indep},e}=\sum_{r\ne r_e}s_{r,e}, \quad s_{r,e}=\min\!\left(1,\sum_{s\in r}K_{es}\right),
```

with Mahalanobis-type kernel $`K_{es}=e^{-0.5 d_{es}^2}`$ and anisotropic distance

```math
d_{es,j}^2=\begin{cases}\dfrac{(x_{e,j}-x_{s,j})^2}{\sigma_{e,j,\text{eff}}^2+\sigma_{s,j,\text{eff}}^2+\sigma_{\text{repro},j}^2} & \text{linear-scale } j\\\\[2ex] \dfrac{(\ln x_{e,j}-\ln x_{s,j})^2}{(\sigma_{e,j,\text{eff}}/x_{e,j})^2+(\sigma_{s,j,\text{eff}}/x_{s,j})^2+(\sigma_{\text{repro},j}/x_{s,j})^2} & \text{log-scale } j\end{cases}
```

where $`\sigma_{e,j,\text{eff}}=\sigma_{E,j}/v_{\text{plot},E}`$. Unstated uncertainties contribute zero variance, delegating to the reproducibility floor ($`\sigma_\text{repro}=\sigma_\text{floor}`$ for linear scale; $`\max(0.01x_s,\sigma_\text{floor})`$ for log scale).

## Gas-state admission

Admissible data are limited to non-fluidized beds with air-equivalent gases, $`|\rho_G/\rho_\text{air}-1|\le0.05`$ and $`|\mu_G/\mu_\text{air}-1|\le0.05`$, at atmospheric pressure and $`T_\text{ref}=25\,^\circ\text{C}`$. Reference properties are $`\rho_\text{ref}=1.177\,\text{kg/m}^3`$, $`\mu_\text{ref}=1.823\times10^{-5}\,\text{Pa·s}`$ (air at 50% RH).

Gas compression from the pressure drop is corrected isothermally (from Darcy's law $`P_\text{in}^2-P_\text{out}^2=2P_\text{out}\Delta P_\text{incompr}`$), assuming venting to atmosphere ($`P_\text{out}=P_\text{atm}=101.325\,\text{kPa}`$):

```math
\Delta P = P_\text{atm}\left(\sqrt{1+2\Delta P_\text{incompr}/P_\text{atm}}-1\right).
```

Reported velocities are reduced to reference conditions:

```math
U_s=\frac{G_m}{\rho_\text{ref}A_\text{cs}}, \qquad U_s=\frac{G_v}{A_\text{cs}}\cdot\frac{P}{P_\text{atm}}\cdot\frac{T_\text{ref}}{T}, \qquad U_s=U_s(P)\cdot\frac{P}{P_\text{atm}}\cdot\frac{T_\text{ref}}{T}.
```

Velocity measured at the vented outlet needs no correction. Per-row gas state resolves in the override order **CSV value → YAML `gas_state` → reference default**; rows failing the air-equivalence or temperature band ($`|T_G-25\,^\circ\text{C}|\le10\,^\circ\text{C}`$) are excluded, and $`P_\text{out}`$ must be uniform across the dataset.

## Admission, counting, independence

- **Admission.** Each CFD dataset declares the experimental rigs it is validated against, with a reported quantitative metric (relative error % or $`R^2`$). Unvalidated numerics are rejected; validation against other numerics does not count.
- **Counting.** Validation sources are distinct physical rigs or simulations, not papers.
- **Independence.** A CFD dataset and its validation rigs form one data component; shared validation links merge components transitively. Each rig/simulation configuration is capped at one vote, and a component at its number of distinct physical rigs. Declared validation rigs absent from the corpus still count toward the cap; CFD configurations add no rig capacity. Fitted datasets, same-facility siblings, and CFD proxies validated against excluded rigs are removed from a model's experimental-accuracy evaluation.

Every dataset carries a facility identifier and explicitly declares the source models fitted on it.

## Dataset corpus

| Authors | Points | Completeness | Consistency | Plot | Instrumentation | Score |
|---|---|---|---|---|---|---|
| [Foumeny et al. (1993)](https://doi.org/10.1016/0017-9310(93)80028-S) | 18 | 0.1 | 1 | 0.8 | 1 | 0.08 |
| [Foumeny et al. (1993)](https://doi.org/10.1016/0017-9310(93)80028-S) | 54 | 0.1 | 1 | 0.8 | 0.5 | 0.04 |
| [Raichura (1999)](https://doi.org/10.1080/089161599269627) | 52 | 0.8 | 1 | 1 | 0.9 | 0.72 |
| [Çarpinlioğlu & Özahi (2008)](https://doi.org/10.1016/j.powtec.2008.01.027) | 48 | 1 | 1 | 1 | 1 | 1.00 |
| [Cheng (2011)](https://doi.org/10.1016/j.powtec.2011.03.026) | 45 | 0.7 | 1 | 1 | 0.5 | 0.35 |
| [Xu et al. (2026)](https://doi.org/10.1016/j.powtec.2025.121784) | 107 | 1 | 1 | 1 | 0.8 | 0.80 |
| [Nikitin et al. (2026)](https://doi.org/10.1103/4xnq-mztf) | 2015 | 1 | 1 | — | 0.8 | 0.80 |

Total: 2339 points.

## Nomenclature

$`v_E`$ dataset trust score; $`v_e`$ point vote weight; $`v_\text{synth},v_\text{complete},v_\text{plot},v_\text{instr},v_\text{consistency},v_\text{density}`$ validity factors; $`\sigma_{e,j}`$ instrumental uncertainty; $`\sigma_\text{repro}`$ reproducibility floor; $`\sigma_\text{floor}`$ domain minimum uncertainty; $`\epsilon_\text{val}`$ CFD validation error; $`\epsilon_\text{check},\sigma_\text{check}`$ consistency residual and noise ruler; $`G_m,G_v`$ mass/volumetric flow; $`A_\text{cs}`$ cross-sectional area; $`d_{es}`$ Mahalanobis-type distance; $`K_{es}`$ support kernel. Full definitions in [Nomenclature](PD-Nomenclature).
