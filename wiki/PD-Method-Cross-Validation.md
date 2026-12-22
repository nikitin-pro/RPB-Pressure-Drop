# Method: Cross-Validation Framework

Advanced counterpart of [Cross-Validation](PD-Cross-Validation). Self-contained mathematical treatment; links lead to other Method pages only.

A three-stage pipeline combines point-wise physical checks with model-level coverage and independent experimental support. The score chain is:

```math
v_{\mathrm{phys},i}^{(m)}=v_{HC,i}^{(m)}\,v_{A,i}^{(m)}, \qquad v_i^{(m)}=v_{\mathrm{phys},i}^{(m)}\,v_{\mathrm{cov}}^{(m)}\,v_{\mathrm{exp}}^{(m)}.
```

Every factor is at most 1; an in-scope non-finite prediction scores zero for coverage accounting.

## Hard constraints

For dry packings the hard-constraint gateway only enforces non-negativity of the predicted pressure drop:

```math
\Delta P \ge -\tau_\text{abs}, \qquad \tau_\text{abs}=0.1\,\text{Pa},
```

the tolerance absorbing numerical noise near zero. Out-of-scope points are excluded; in-scope non-finite predictions are retained as failures.

## A-type rules

A-type rules are local physical-monotonicity checks. The Forchheimer decomposition $`\Delta P/L=\alpha\mu_G U_s+\beta\rho_G U_s^2`$ separates a viscous-dominated laminar regime from an inertia-dominated turbulent regime, giving two rules:

- **Laminar stress test** ($`Re_m<1000`$): $`\Delta P/L\propto\mu_G U_s/D_p^2`$, monotonic increase with $`U_s`$.
- **Turbulent stress test** ($`Re_m>10`$): $`\Delta P/L\propto\rho_G U_s^2/D_p`$, monotonic increase with $`U_s`$.

Both declare the control parameter $`\zeta=Re_m=\frac{\rho_G U_s D_p}{\mu_G(1-\varepsilon)}`$ and expected direction $`s_r=+1`$. The transitional band $`10<Re_m<1000`$ belongs to both, so a point there must satisfy both expectations.

<figure>
  <img src="src/a-rule-routine.svg" alt="A-type rule routine" width="75%">
  <figcaption><i>A-type rule routine.</i></figcaption>
</figure>

**Safety gates.** A rule scores a point only if: input/output contexts match; $`\ge40`$ active points exist for a 40-point neighborhood; the output is finite; and the rule declares a target output present in the dataset. Active points are $`\mathcal{N}_\text{active}=\{i\in\mathcal{I}_\text{cons}:y_i\text{ finite}\}`$, restricted per rule to its regime band.

**Scaling.** Inputs are scaled to avoid scale dominance; outputs are not (Spearman is rank-based). Physical scaling uses the inverse hyperbolic sine:

```math
\psi_{i,j}=\text{asinh}\!\left(\frac{x_{i,j}}{x_{\text{ref},j}}\right), \qquad x_{\text{ref},j}=\max(q_{0.1}(|x_j|),\,s_{\min,j}),
```

followed by statistical whitening $`\xi_{i,j}=[L^{-1}(\psi_i-\bar\psi)]_j`$ with $`L`$ the Cholesky factor of the context covariance. In whitened space, Euclidean distance equals the Mahalanobis distance of the original context.

**Neighborhood and correlation.** A `BallTree` on $`\xi_i`$ gives each point its 40 nearest active neighbors (including itself); local monotonicity is the Spearman rank correlation $`\rho_i`$ over the neighborhood.

**Reliability filters.** Max mean neighbor distance $`\bar d_i\le2\,\text{median}_i(\bar d_i)`$; local sensitivity $`\frac{1}{|\mathcal{N}^{(r)}_\text{active}|}\sum|\rho_i|\ge\tau_A`$; local flatness $`\text{dev}_i>s_\min`$; output uniqueness $`\ge0.3`$. The threshold $`\tau_A=c_\tau\sqrt{2/(\pi(|\mathcal{N}_{\text{nb},i}|-1))}=0.1`$ sits in the gap between the noise bulk and signal tail. Distance/flatness violations skip per-point; sensitivity/uniqueness skip per-rule.

**Score.** With expected direction $`s_r`$:

```math
v_{A,i,r}^{(m)}=\begin{cases}1 & s_r\rho_i\ge-\rho_\text{flat}\\\\ \dfrac{s_r\rho_i+\rho_0}{\rho_0-\rho_\text{flat}} & -\rho_0<s_r\rho_i<-\rho_\text{flat}\\\\ 0 & s_r\rho_i\le-\rho_0\end{cases}
```

with $`\rho_0=0.5`$ (strong contradiction) and $`\rho_\text{flat}=1/\sqrt{|\mathcal{N}_{\text{nb},i}|-1}`$ (self-adapting noise floor). Per-rule scores combine as the worst violation $`v_{A,i}^{(m)}=\min_r v_{A,i,r}^{(m)}`$ (neutral 1 where no rule scores), applied once as $`v_i^{(m)}\leftarrow v_i^{(m)}\cdot v_{A,i}^{(m)}`$.

## Coverage reliability

With $`\mathcal{I}_m`$ the in-scope considered points, coverage is the complementary failure fraction (neutral $`v_\text{cov}^{(m)}=1`$ when the scope contains no considered points):

```math
v_{\mathrm{cov}}^{(m)}=1-\frac{1}{|\mathcal{I}_m|}\sum_{i\in\mathcal{I}_m}\mathbf{1}\!\left[\tilde y_i^{(m)}\text{ non-finite}\ \lor\ v_{\mathrm{phys},i}^{(m)}<\tau\right].
```

## Experimental support

Each model is evaluated at in-scope independent experimental/CFD points. Per-point relative deviation and agreement:

```math
\delta_e^{(m)}=\frac{|\tilde y_e^{(m)}-y_e|}{\max(|y_e|,\,y_\text{floor})}, \qquad q_e^{(m)}=1-\delta_e^{(m)}, \qquad y_\text{floor}=5\,\text{Pa}.
```

Non-finite in-scope predictions get $`q_e=0`$; accurate predictions approach 1; severely wrong finite predictions give $`q_e<0`$. Dataset vote weight $`w_E=\min(1,\kappa v_E)`$ with $`\kappa=\min(1/\max_E v_E,\,1.25)`$; per-point weight $`w_e=w_{E(s)}/n_s`$ prevents large-dataset dominance. The model score is the weighted median:

```math
v_{\mathrm{exp}}^{(m)}=\operatorname{wmedian}_{e\in\mathcal{E}_m}(q_e^{(m)},w_e).
```

$`v_\text{exp}`$ may be negative (clipped at zero when used as a network target). With no independent in-scope data, $`v_\text{exp}^{(m)}`$ falls back to the median $`v_\text{exp}`$ of scored models if data occupy $`\ge20\%`$ of the design space, else $`0.5`$. Occupancy is the share of $`3^{|\mathcal{J}|}=3^6`$ equal-population cells containing $`\ge1`$ data point.

**Leakage exclusions** (model-specific, before the median): every dataset declaring $`m`$ as fitted is excluded, plus same-facility siblings; a CFD dataset is excluded when any direct entry in its validation scope belongs to the excluded facility set. Facility identity follows the rig/simulation configuration, not the author. The same rule governs the residual-network leakage mask.

## Champion selection

The candidate set holds every model above the absolute threshold $`\tau=0.5`$:

```math
C_i=\{m:v_i^{(m)}\ge\tau\}, \qquad m_i^*=\operatorname*{arg\,max}_{m\in C_i}v_i^{(m)}.
```

Exact ties break by higher physics validity, larger input-context size, then later publication year. The final validity is clipped, $`v_i=\text{clip}(v_i^{(m^*)},0,1)`$, while the physics-only score $`v_{\mathrm{phys},i}^{(m^*)}`$ is retained separately for baseline weighting. There is no relative winner band and no consensus or neighborhood-support factor.

## Nomenclature

$`v_{\mathrm{phys}},v_{HC},v_A`$ physics / hard-constraint / A-rule validity; $`v_\text{cov},v_\text{exp}`$ coverage and experimental scores; $`v_i^{(m)},v_i`$ per-model / final champion validity; $`\tau=0.5`$ admissibility threshold; $`\tau_\text{abs}`$ hard-constraint tolerance; $`\rho_i`$ Spearman correlation; $`\rho_0,\rho_\text{flat}`$ contradiction / noise-floor thresholds; $`\tau_A`$ sensitivity threshold; $`\delta_e,q_e`$ deviation / agreement; $`w_E,w_e,\kappa`$ vote weights; $`C_i,m_i^*`$ candidate set / champion. Full definitions in [Nomenclature](PD-Nomenclature).
