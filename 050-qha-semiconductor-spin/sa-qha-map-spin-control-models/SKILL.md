---
name: sa-qha-map-spin-control-models
description: "Use when you need to derive a validated spin-control Hamiltonian from device-level predictions."
---

# Map semiconductor models to control

## Inputs and scope

Device eigenstates/derivatives, electric/magnetic drive geometry, operating point and noise model. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify the retained spin/valley/orbital subspace and the microscopic drive/noise operators.
2. Check projection, state phases, units, selection rules and coupling strengths against small reference cases.
3. Bridge supported QTCAD EDSR or independent outputs to QuTiP with an explicit data contract.
4. Compare reduced dynamics with a larger subspace and quantify leakage, nonadiabatic effects and operating-point sensitivity.
5. Confirm pulse/readout predictions outside fitted calibration and state what device or control evidence remains absent.

## Checks and failure handling

- A resonant two-level Rabi prediction can omit valley/orbital leakage.
- Device-level matrix elements are not a measured gate fidelity.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Device-to-control mapping, reduction/leakage checks, predicted observables and validation requirements. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
