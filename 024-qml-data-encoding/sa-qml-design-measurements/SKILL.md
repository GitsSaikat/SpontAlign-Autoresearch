---
name: sa-qml-design-measurements
description: "Use when you need to choose valid readouts and estimate measurement cost for a QML task."
---

# Design QML measurements and observables

## Inputs and scope

Task output, observable definitions, wire ordering, backend, and precision or shot budget. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify Hermitian observables, eigenvalue ranges, basis rotations, and the mapping from measured statistics to predictions.
2. Separate state/probability access available only in simulation from sample/expectation interfaces intended for hardware.
3. Group compatible measurements only under a valid commutation/measurement rule and count distinct settings.
4. Check readout values against exact small-system calculations and verify qubit/bit ordering with asymmetric test states.
5. Allocate shots by development evidence and preserve raw counts with every derived expectation.

## Checks and failure handling

- Do not estimate non-diagonal observables from computational-basis counts without basis changes.
- Include measurement covariance and setting overhead when estimating uncertainty or mitigation cost.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Observable/readout contract, measurement schedule, count-to-statistic checks, and cost estimate. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
