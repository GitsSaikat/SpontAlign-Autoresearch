---
name: sa-qml-lock-study-protocol
description: "Use when you need to define a prospective, resource-aware protocol for a QML experiment or replication."
---

# Lock a QML study protocol

## Inputs and scope

Question, independent sampling unit, data/source availability, candidate methods, and resource ceiling. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the estimand or scientific contrast and distinguish pilot, exploratory, and confirmatory stages.
2. Freeze data construction, train/development/test roles, feature scaling, qubit mapping, ansatz, observables, seeds, optimizer, and model-selection rules.
3. Declare exact versus finite-shot execution, noise channels, compilation policy, and classical baselines.
4. Budget all training, tuning, gradients, mitigation, calibration, and evaluation circuit calls and shots.
5. Save a timestamped immutable protocol before dependent execution; append amendments with reasons and mark their affected analyses exploratory.

## Checks and failure handling

- A local hash records content identity; it does not establish independently witnessed preregistration.
- Do not choose the independent unit as repeated shots when the claim concerns new datasets, tasks, or devices.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Locked study protocol, data-access boundaries, analysis plan, budget, and amendment policy. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
