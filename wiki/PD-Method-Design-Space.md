# Method: Design Space and Baseline Solution

Advanced counterpart of [Dataset Generation](PD-Dataset-Generation). Self-contained mathematical treatment; links lead to other Method pages only.

## Design space parameters

| Name | Symbol | Scaling | Range | $`\sigma_\text{floor}`$ | Units |
|---|---|---|---|---|---|
| *Design parameters* | | | | | |
| Packing equivalent diameter | $`D`$ | linear | 0.05–5 | $`5\times10^{-4}`$ | m |
| Normalized packing length | $`L/D`$ | log | 1–100 | 1 mm | — |
| Normalized particle diameter | $`D_p/D`$ | log | 1/500–1/1.5 | 0.5 mm | — |
| Particle sphericity | $`\phi_s`$ | linear | 0.5–1 | 0.02 | — |
| Void fraction | $`\varepsilon`$ | linear | 0.36–0.7 | 0.01 | — |
| *Operating parameter* | | | | | |
| Superficial velocity (reference state) | $`U_s`$ | log | 0.01–5 | 0.01 | m/s |

Parameters are treated as independent when they do not correlate with other inputs. The independence of void fraction hinges on sphericity: for highly spherical particles ($`\phi_s\to1`$) void fraction is mainly set by the wall effect dictated by $`D_p/D`$, but as sphericity decreases the compaction method dominates and $`\varepsilon`$ becomes effectively independent — so it is treated as an independent variable here.

$`L`$ and $`D_p`$ are normalized by $`D`$ as $`L/D`$ and $`D_p/D`$ to ensure manufacturable ranges, with absolute cuts $`L=[0.1,10]\,\text{m}`$ and $`D_p=[2,50]\,\text{mm}`$. Points outside these bounds are excluded, yielding the considered design space $`|\mathcal{I}|_\text{cons}<|\mathcal{I}|`$. Gas properties ($`\rho_G,\mu_G`$) are fixed at the reference state and add no dimensionality.

## Sobol sampling and refinement

The considered space is a 6D unit hypercube sampled with a scrambled Sobol sequence (quasi-Monte Carlo). Low-discrepancy sequences reduce discrepancy while ensuring projective uniformity, eliminating gaps and clumping — important for reduced-order and surrogate modeling. The scrambled sequence produces an index set $`\mathcal{I}`$ with $`|\mathcal{I}|=2^m`$ points, fixed by a seed for reproducibility. The exponent $`m`$ respects the structural minimum $`m=|\mathcal{J}|=6`$ (one point per cell) and was raised heuristically from $`m=6`$ to the largest feasible $`m=22`$.

Because the sequence populates incrementally, each refinement level $`m\to m+1`$ is compared against the previous one on five pairwise criteria:

- total-variation distance of the champion redistribution ($`\le2\%`$);
- relative drift of champion validity over the 90th percentile ($`\le5\%`$);
- change in A-rule coverage ($`\le0.1`$ pp);
- change in the blind-point fraction ($`\le0.1`$ pp);
- Jaccard similarity of the induced blind-spot rule sets ($`\ge0.9`$).

Convergence additionally requires a Monte Carlo precision condition on the blind fraction: the 95% CI half-width must not exceed $`\max(0.05\,\text{pp},\,1\%\times\text{blind rate})`$. A patience of two consecutive satisfying levels guards against spurious single-level agreement.

## Input parameter scaling

Linear scaling is used where a unit difference at the lower bound is as physically significant as at the upper bound; logarithmic scaling where a *log* difference is. Each raw Sobol column $`u\in[0,1)`$ is first rescaled to the closed interval so physical extrema are reachable:

```math
\tilde{u}_{i,j}=\frac{u_{i,j}-\min_i u_{i,j}}{\max_i u_{i,j}-\min_i u_{i,j}}\in[0,1].
```

Physical values are then mapped by scaling regime:

```math
x_{i,j}=\begin{cases}x_j^{\min}+\tilde{u}_{i,j}(x_j^{\max}-x_j^{\min}) & \text{linear}\\\\ 10^{\log_{10}x_j^{\min}+\tilde{u}_{i,j}(\log_{10}x_j^{\max}-\log_{10}x_j^{\min})} & \text{logarithmic}\end{cases}
```

Dependent parameters are ratios of base features: the sampled coordinate sets the ratio, multiplied by the base feature at the same point ($`L/D\to L`$, $`D_p/D\to D_p`$).

## Baseline solution

The adopted pressure drop correlations are denoted **source models**; together they cover the considered design space. The full ensemble, with formulations and claimed validity ranges, is given in the model table (appendix). Highly specific models with very narrow coverage began to emerge in the late 1970s. Several models could not be confirmed against original papers and were adopted from review studies (Eisfeld & Schnitzlein 2001; Erdim et al. 2015); these are flagged in the coverage figure below.

Each model's coverage is set by the input-parameter ranges for which it was validated, encoded as a set of **validity criteria** taken from the corresponding paper. The **default-validity principle** applies to parameters the authors neither discuss nor allow to be derived explicitly: the model is assumed valid over the entire considered range of that parameter. For example, Rose & Rizk (1949) do not discuss the effect of packing length on pressure drop, so their correlation is taken as valid across the full considered $`L/D`$ range.

The source-model output (pressure drop) constitutes a machine-learning dataset with $`|\mathcal{J}|=6`$ input and $`|\mathcal{K}|=1`$ output dimensions. The output shares the logarithmic scaling regime of the inputs and is corrected for gas compressibility:

```math
\Delta P = P_\text{atm}\left(\sqrt{1+2\Delta P_\text{incompr}/P_\text{atm}}-1\right),
```

assuming venting to atmosphere ($`P_\text{out}=P_\text{atm}`$).

<figure>
  <img src="src/models-coverage.svg" alt="Models coverage" width="100%">
  <figcaption><i>Packed bed design space coverage by existing semi-empirical correlations, with confirmation by the full text of publications.</i></figcaption>
</figure>

## Nomenclature

$`D,L,D_p`$ bed diameter, length, particle diameter; $`\phi_s`$ sphericity; $`\varepsilon`$ void fraction; $`U_s`$ superficial velocity; $`\rho_G,\mu_G`$ gas density/viscosity; $`\mathcal{I},\mathcal{I}_\text{cons}`$ full / considered index sets; $`\mathcal{J}`$ input dimension set; $`m`$ Sobol exponent / refinement level; $`\tilde{u},u`$ rescaled / raw Sobol coordinates; $`\sigma_\text{floor}`$ reproducibility floor. Full definitions in [Nomenclature](PD-Nomenclature).
