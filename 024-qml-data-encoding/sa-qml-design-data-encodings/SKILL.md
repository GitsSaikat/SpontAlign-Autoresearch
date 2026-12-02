---
name: sa-qml-design-data-encodings
description: "Use when you need to select and test angle, amplitude, basis, IQP, or re-uploading feature encodings."
---

# Design and compare quantum encodings

## Inputs and scope

Feature schema, task invariances, qubit/depth constraints, backend, and matched classical feature maps. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State how each feature enters gates or amplitudes, including scale, ordering, padding, normalization, and periodic identifications.
2. Check whether the encoding is injective over the relevant domain and identify collisions or invariances that could erase the target signal.
3. Compare candidate encodings using the same split and a fixed tuning budget.
4. Measure preparation gates/depth, gradient behavior where relevant, and classical feature-map controls.
5. Freeze the selected encoding before final evaluation and preserve transformation code with the model.

## Checks and failure handling

- Check zero vectors and nonsmooth normalization in amplitude preparation.
- Parameter-shift differentiability of gate angles does not imply every data/state-preparation parameter is differentiable.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Encoding contract, collision/gradient checks, resource counts, and matched comparison. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
