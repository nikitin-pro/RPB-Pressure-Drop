# Composite Surrogate Model

The final product: one fast neural-network surrogate that replaces the whole ensemble of correlations for design and optimization of packed-bed units.

## Idea

The composite surrogate combines three neural networks. A **baseline** network reproduces the champion predictions everywhere; a **residual** network learns small corrections from independent experimental and CFD data; a **validity** network estimates how trustworthy the combined prediction is. Where data support a correction, the residual reshapes the baseline; elsewhere the baseline passes through untouched.

<figure>
  <img src="src/composite-principle.svg" alt="Composite principle" width="60%">
  <figcaption><i>Augmenting baseline predictions (two competing champions) with a residual network supported by two independent facilities.</i></figcaption>
</figure>

## Why this construction

Extrapolation stays governed by validated correlations, data-driven corrections are confined to regions with real evidence, and outside the data the output degrades gracefully to a pure correlation rather than an unconstrained network guess.

## Training pipeline

Inputs come from the design space; baseline targets from the champion solution; residual targets from the discrepancies between admitted experimental/CFD points and the baseline. Facility-specific offsets are learned for training but excluded from the served output.

<figure>
  <img src="src/nn-architecture.svg" alt="Training workflow" width="100%">
  <figcaption><i>Neural network training workflow with dataset sources.</i></figcaption>
</figure>

## Using the surrogate

The composite surrogate model is available for query at a [dedicated web interface](https://framework.nikitin-pro.ru/rpb-dry/).

---

> **Advanced version:** the full treatment — network architectures, loss and validity gating, parameter processing, and the composite augmentation scheme — is in [Method: Neural Networks](PD-Method-Composite-Surrogate), including all equations, figures, and nomenclature.
