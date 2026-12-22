# Method: Gap Detection Framework

Advanced counterpart of [Gap Detection](PD-Gap-Detection). Self-contained mathematical treatment; links lead to other Method pages only.

The routine transitions from discrete binary classification to continuous geometric generalization in four stages.

## Binary coverage mapping

A binary indicator $`b\in\{0,1\}^{|\mathcal{I}|}`$ flags each design point: $`b_i=1`$ (blind) if the final champion validity $`v_i<0.5`$ or the champion prediction is unavailable; otherwise $`b_i=0`$ (covered). The label marks where physics checks and experimental support leave no admissible champion. The blind-point fraction is $`\frac{1}{|\mathcal{I}|_\text{cons}}\sum_i b_i`$.

## Rule extraction

A descriptive `DecisionTreeClassifier` (scikit-learn) is trained on the geometrically-valid Sobol inputs $`\mathcal{X}\in\mathbb{R}^{|\mathcal{I}|\times|\mathcal{J}|}`$ to predict $`b_i`$. A 100-leaf cap enforces a concise, human-readable partition; a 1% minimum-leaf-sample fraction merges small neighboring anomalies; balanced class weighting keeps the tree sensitive to rare blind spots nested in well-covered zones.

The tree is traversed root-to-leaf to build bounds for each blind region. Thresholds within 5% of the empirical range of the considered space are treated as inert and removed. Over the relaxed region $`\text{Reg}`$:

```math
S(\text{Reg})=\frac{|\mathcal{I}\cap\text{Reg}|}{|\mathcal{I}|_\text{cons}}, \qquad C(\text{Reg})=\frac{1}{|\mathcal{I}\cap\text{Reg}|}\sum_{i\in\mathcal{I}\cap\text{Reg}}b_i.
```

Regions with $`C(\text{Reg})\le0.5`$ are discarded; a rule whose every term is inert is discarded entirely. Retained thresholds are compiled into logical expressions (e.g. "$`U_s>3.5`$ AND $`L\le10`$"). Boundary relaxation can nest later rules inside wider earlier ones; such redundant entries are pruned.

## Nested Sobol refinement

The design space is refined $`m\to m+1`$ (see [Method: Design Space](PD-Method-Design-Space)). Structural stability between consecutive levels requires:

- champion-distribution total-variation distance $`\le2\%`$;
- champion-validity drift over the 90th percentile $`\le5\%`$;
- A-rule coverage change $`\le0.1`$ pp;
- blind-rate change $`\le0.1`$ pp;
- blind-rule set Jaccard similarity $`\ge0.9`$.

A patience of two consecutive satisfying levels avoids spurious single-level agreement. Additionally, at the current level the blind-rate 95% CI half-width must not exceed $`\max(0.05\,\text{pp},\,1\%\times\text{blind rate})`$ — a relative-plus-absolute-floor rule that neither stops too early at large blind fractions nor fails to stop.

## Coverage statistics

The covered fraction of the considered design space is reported at each validity threshold, with overlap counts (how many models cover a point) showing the decay of overlap-powered confidence.

## Nomenclature

$`b_i`$ blind indicator; $`v_i`$ final champion validity; $`\mathcal{I},\mathcal{I}_\text{cons}`$ index sets; $`\mathcal{X}`$ input matrix; $`\text{Reg}`$ relaxed region; $`S(\text{Reg}),C(\text{Reg})`$ region size / confidence; $`m`$ refinement level. Full definitions in [Nomenclature](PD-Nomenclature).
