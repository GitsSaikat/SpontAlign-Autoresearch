---
name: sa-qml-execute-pennylane
description: "Use when you need to build and run verified PennyLane QNodes for a QML investigation."
---

# Execute PennyLane research circuits

## Inputs and scope

Installed release, circuit/observable contract, device capabilities, interface, shot mode, and resource limit. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the actual device and QNode signatures and select only supported gates, measurements, and differentiation paths.
2. Start with a small asymmetric state/readout test to verify wire ordering, outputs, and interface gradients.
3. Execute analytic and finite-shot cases separately with recorded random seeds and parameter binding.
4. Batch or broadcast only after checking that samples, parameters, and measurement axes retain the intended meaning.
5. Record device, transforms, compiled circuit resources, and raw results; preserve a simple uncompiled reference.

## Checks and failure handling

- Never interpret analytic state access as a hardware measurement capability.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Version-matched QNode/device recipe, exact/shot checks, execution record, and resource profile. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
