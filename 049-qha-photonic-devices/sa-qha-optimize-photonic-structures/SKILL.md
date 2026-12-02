---
name: sa-qha-optimize-photonic-structures
description: "Use when you need to search photonic geometries while testing gradient correctness, fabrication limits, and numerical artifacts."
---

# Optimize photonic structures

## Inputs and scope

Geometry parameterization, optical objective, material/process constraints, and solver budget. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define a task-relevant multi-wavelength/polarization objective and feasible fabrication rules.
2. Validate baseline energy balance and convergence before optimization.
3. Verify supported adjoint/autodiff gradients against independent finite differences for a small smooth problem.
4. Run a bounded search with fixed numerics and retain failed/nonphysical candidates.
5. Confirm the frozen design with finer/different numerical settings, process perturbations and held-out wavelengths rather than optimizing a discretization artifact.

6. When the task uses the supplied photonics/optics methods, read [the documented extension](references/photonics-documented-scope.md) and [scientific extension](references/photonics-extension.md). Preserve the original scope, match physical conventions and use the selected definitions for a small discriminating check before scaling or claiming confirmation.

## Checks and failure handling

- Differentiability and adjoint support are solver/version/task-specific.
- Sharp mesh-dependent features or thresholded geometry can invalidate a naive gradient.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Optimization record, gradient/reference checks, frozen design and robust confirmation. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)

- [Photonics source excerpts](references/photonics-source-excerpts.json)
- [Photonics source-use record](references/photonics-source-use.json)
- [Photonics documented definitions](references/photonics-documented-definitions.json)
- [Photonics source attribution](references/photonics-source-attribution.json)
