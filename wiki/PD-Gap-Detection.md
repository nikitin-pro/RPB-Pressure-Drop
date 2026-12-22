# Gap Detection

Finding the blind spots: regions of the design space where no model provides reliable predictions.

#### From scores to a coverage map

The champion's final validity at each design point is turned into a simple flag: *covered* if validity is at least 0.5, *blind* otherwise (including points where no champion prediction exists).

#### Extracting interpretable rules

A decision tree learns to separate covered from blind regions. Its branches are read back as human-readable rules — for example, "at small tube-to-particle ratios and low velocity, no model is reliable." Each rule reports the fraction of the design space it occupies and the confidence that the region is genuinely blind.

#### Refining the search

The design-space sample is refined level by level until the detected gaps stop changing and their statistical uncertainty is small. This ensures the reported blind spots are stable features of the model ensemble, not artifacts of a particular sampling density.

#### Coverage statistics

The fraction of the design space covered at each validity threshold is reported as a histogram, showing how confidence decays as more overlapping models are required.

---

> **Advanced version:** the full treatment — binary coverage mapping, tree-based rule extraction, nested Sobol refinement, and the two-part convergence criterion — is in [Method: Gap Detection Framework](PD-Method-Gap-Detection), including all equations, figures, and nomenclature.
