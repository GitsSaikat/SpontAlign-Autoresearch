---
name: sa-qml-study-expressivity
description: "Use when you need to test which target functions or task structures a quantum model can represent and learn."
---

# Study expressivity and inductive bias

## Inputs and scope

Encoding/ansatz family, observable, data domain, task symmetry, and classical comparison families. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Derive or numerically characterize the relevant function family on tractable small circuits.
2. Identify periodicity, Fourier support, invariances, and symmetries imposed by encoding and readout.
3. Construct target families that distinguish representational limits from optimization failure.
4. Compare entangler removal and feature-matched classical functions under matched fitting opportunity.
5. Report trainability and generalization separately from representational capacity.

## Checks and failure handling

- More parameters, entanglement, or circuit depth does not imply useful inductive bias.
- Numerical interpolation of a finite sample is not a universal approximation proof or quantum advantage.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Function-family analysis, discriminating tasks, component controls, and scope-limited expressivity findings. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
