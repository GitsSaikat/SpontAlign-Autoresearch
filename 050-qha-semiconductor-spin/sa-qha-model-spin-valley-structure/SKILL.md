---
name: sa-qha-model-spin-valley-structure
description: "Use when you need to evaluate spin-qubit properties with explicit multiscale and disorder assumptions."
---

# Model spin and valley structure

## Inputs and scope

Material/heterointerface model, confinement states, magnetic field, and intended spin/valley observable. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State effective-mass/atomistic approximations, valley/spin-orbit terms, strain and interface/disorder representation.
2. Verify basis, crystal/field orientation, g-tensor and energy/unit conventions on simple symmetry limits.
3. Use supported QTCAD calculations or a validated independent reduced model with explicit execution status.
4. Converge mesh/atomistic domain/basis and vary plausible disorder/interface conditions.
5. Test whether a trend survives uncertainty and compare independent observables before claiming a robust spin architecture.

## Checks and failure handling

- A single ideal interface configuration is not a calibrated disorder/yield model.
- Missing microscopic physics cannot be repaired solely by mesh refinement.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Multiscale model, symmetry/convergence checks, disorder sensitivity and limited design conclusions. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
