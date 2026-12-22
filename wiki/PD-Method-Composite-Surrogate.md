# Method: Neural Networks

Advanced counterpart of [Composite Surrogate Model](PD-Composite-Surrogate). Self-contained mathematical treatment; links lead to other Method pages only.

## Architectures

Three single-output networks are trained on positions where the champion returns a validated prediction:

1. **Baseline NN** — surrogate for the champion baseline solution, target $`\xi_{B,i}`$, prediction $`\hat\xi_B(x_i)`$.
2. **Residual NN** — correction to the baseline, trained with the baseline frozen.
3. **Validity NN** — validity probability of the composite prediction.

The production model combines all three into one artifact with embedded preprocessing.

<figure>
  <img src="src/nn-architecture.svg" alt="NN training workflow" width="100%">
  <figcaption><i>Neural network training workflow with dataset sources.</i></figcaption>
</figure>

## Parameter processing

Inputs are standardized (log-transformation for log-scaled parameters). Outputs pass two reversible stages — physical transform then statistical scaling:

```math
\psi_i=\text{asinh}(y_i/y_\text{ref}), \qquad \xi_i=(\psi_i-\psi^\text{med})/s, \qquad y_\text{ref}=\max(q_{0.1}(|y|),\,s_\min),
```

giving a smooth linear-to-log transition and a dimensionless output with roughly unit spread and zero median. Residuals are transformed similarly but without median shift (zero-centered by construction):

```math
\psi_R=\text{asinh}(\delta/\delta_\text{ref}), \qquad \xi_R=\psi_R/s_R,
```

with $`\delta_\text{ref}=\max(q_{0.1}(|\delta|),s_\min)`$ and $`s_\text{res}=\max(1.4826\,\text{median}|\psi_\text{res}|,\,0.01)`$ (median about zero, training residuals only). All transform statistics are computed on training splits only and applied unchanged to validation/test/production.

<figure>
  <img src="src/parameter-processing.svg" alt="Parameter processing" width="100%">
  <figcaption><i>Parameter processing algorithm.</i></figcaption>
</figure>

## Training

**Dataset sources and splits.** Baseline predictions over the considered space are split 8:2 train/validation. Validity targets are $`p_i^\text{target}\in[0,1]`$ from the clipped champion validity $`v_i`$; design points keep the 8:2 split, experimental/CFD data are assigned at facility level. Champion-blind experimental points act as validity anchors (target $`v_e`$); anchors with $`v_e<0.5`$ keep the invalid label and carry an extra loss factor $`v_e`$.

The validity target is shaped by a logistic sigmoid centered on $`\tau=0.5`$ with 2% epistemic uncertainty:

```math
p_i^\text{target}=\text{clip}\!\left[\sigma(v_i),\,0.02,\,0.98\right], \qquad \sigma(v)=\left(1+e^{(\tau-v)/0.05}\right)^{-1}.
```

**Residual structure.** The residual splits into global, facility-specific, and noise parts:

```math
\delta(x_e,r_e)=\delta_g(x_e)+\delta_r(x_e,r_e)+\epsilon_e,
```

where $`\delta_r`$ is a training-only nuisance offset excluded from production. Away from data, the global residual is pulled to zero: every design point is a zero-residual target with weight $`w_0(x)=w_\text{far}[1-g(x)]W_\text{exp}/\sum_{x'}[1-g(x')]`$, where $`g(x)=\exp(-\min_e\sum_j d_j(x,x_e)^2)`$ measures closeness to the nearest admissible point (per-input bands: 5% for $`D,L,D_p`$; 2.5% for $`U_s`$; 0.1 for $`\phi_s`$; 0.05 for $`\varepsilon`$), and $`w_\text{far}=1`$. The residual training set may be expanded by up to 10% synthetic exclusion points (target $`\delta_s^\text{target}=0`$, weight $`v_s=0.5`$). Experimental/CFD points outside the champion domain but inside the considered space are injected into baseline training with weight $`v_e`$ and no validity gate.

**Losses.** With validity indicators $`\mathbf{1}_i=\mathbb{I}(v_i\ge0.5)`$ and $`\mathbf{1}_e=\mathbb{I}(y_e\text{ exists})\cdot\mathbb{I}(y_e\text{ not leakage})\cdot\mathbb{I}(y_e\text{ inside baseline domain})`$ (baseline-domain inclusion requires all eight nearest design points to carry a validated champion):

```math
\mathcal{L}_B=\frac{\sum_i\mathbf{1}_i\,v_{\mathrm{phys},i}^{(m^*)}\,\text{Huber}(\xi_{B,i}-\hat\xi_B(x_i),0.5)}{10^{-6}+\sum_i\mathbf{1}_i\,v_{\mathrm{phys},i}^{(m^*)}},
```

```math
\mathcal{L}_R=\frac{1}{|\mathcal{R}|}\sum_{r\in\mathcal{R}}\frac{\sum_{e\in r}\rho_e v_e\mathbf{1}_e\,\text{Huber}(\xi_{R,e}^\text{target}-\hat\xi_R(x_e,r_e),0.5)}{10^{-6}+\sum_{e\in r}v_e\mathbf{1}_e}+\frac{\lambda_r}{|\mathcal{R}|}\sum_{r\in\mathcal{R}}\frac{\sum_{e\in r}\mathbf{1}_e[\hat\xi_r(x_e,r_e)]^2}{10^{-6}+\sum_{e\in r}\mathbf{1}_e},
```

```math
\mathcal{L}_V=\frac{\sum_i w_i\,\text{BCE}(\hat p_i,p_i^\text{target})}{10^{-6}+\sum_i w_i}.
```

The baseline is weighted by pre-support validity $`v_{\mathrm{phys},i}^{(m^*)}`$ so the support boost does not pull it toward data clusters. In $`\mathcal{L}_R`$, per-facility normalization makes $`v_e`$ a within-facility relative weight; dataset trust acts between facilities via $`\rho_e=w_{E(e)}`$ ($`\kappa`$ over training facilities only; synthetic points use $`\rho=1`$). $`\mathcal{R}`$ is the set of training facilities with $`\ge1`$ valid position; $`\lambda_r\leftarrow\lambda_r\cdot1.5^{\mathbf{1}(\text{RMS}>0.5)-\mathbf{1}(\text{RMS}<0.1)}`$ keeps the facility offset small but non-zero.

**Validity weights.** $`w_i=w_\text{class}\cdot w_\text{boundary}\cdot w_{HC}`$, with class balancing $`w_\text{class}=n/2n^+`$ (accepted) or $`n/2n^-`$ (rejected), boundary emphasis $`w_\text{boundary}=1+e^{-50(p^\text{target}-0.5)^2}`$, and invalidating weight $`w_{HC}=1+2\cdot\mathbf{1}(v_i<\tau)`$ (3 for invalid points).

## Composite output

The residual network shapes the baseline predictions into the served composite output. The figure below illustrates a 1D slice: two competing champions form the baseline, two independent facilities provide four residual-training points, and the residual augments the baseline into the final output. Outside data support the global residual vanishes and the output reduces to the validated baseline.

<figure>
  <img src="src/composite-principle.svg" alt="Composite principle" width="50%">
  <figcaption><i>Augmenting baseline predictions (two competing champions) with a residual network (two independent facilities) to obtain the composite output.</i></figcaption>
</figure>

## Nomenclature

$`\xi_B,\xi_R,\psi`$ scaled output / residual / physical transform; $`\hat\xi_B,\hat\xi_R,\hat p`$ network predictions; $`\delta_g,\delta_r,\epsilon`$ global / facility / noise residual; $`p_i^\text{target}`$ validity target; $`\sigma(v)`$ shaping sigmoid; $`g(x),w_0`$ data closeness / zero-residual weight; $`\mathbf{1}_i,\mathbf{1}_e`$ validity indicators; $`\mathcal{L}_B,\mathcal{L}_R,\mathcal{L}_V`$ losses; $`\rho_e,w_e,v_e`$ trust / vote weights; $`\lambda_r`$ facility-offset penalty; $`w_\text{class},w_\text{boundary},w_{HC}`$ validity weights. Full definitions in [Nomenclature](PD-Nomenclature).
