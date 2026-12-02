---
name: sa-qha-simulate-electromagnetic-devices
description: "Use when you need to build and audit electromagnetic calculations for quantum-device observables."
---

# Simulate electromagnetic device physics

## Inputs and scope

Geometry, materials, boundary/port definitions, solver availability, and desired observable. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Translate the physical question into electrostatic, eigenmode, driven, or transient equations with explicit assumptions.
2. Verify geometry/mesh units, material tensors, conductor/superconductor models, junction representations, and ports.
3. Reproduce an analytic or supplied tiny benchmark before using Palace or another authorized solver on a new design.
4. Run within declared discretization/frequency/budget limits and retain configuration, mesh, solver status and raw fields.
5. Check energy balance, mode normalization, extraction consistency, and sensitivity before interpreting a device improvement.

6. When the task uses the supplied photonics/optics methods, read [the documented extension](references/photonics-documented-scope.md) and [scientific extension](references/photonics-extension.md). Preserve the original scope, match physical conventions and use the selected definitions for a small discriminating check before scaling or claiming confirmation.

## Checks and failure handling

- A meshed geometry and a completed solve do not establish the intended physical model.
- Do not claim a solver run when only a configuration or layout was generated.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Model/configuration, actual solver evidence or unexecuted recipe, conservation checks, and scoped observables. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)

- [Photonics source excerpts](references/photonics-source-excerpts.json)
- [Photonics source-use record](references/photonics-source-use.json)
- [Photonics documented definitions](references/photonics-documented-definitions.json)
- [Photonics source attribution](references/photonics-source-attribution.json)
