---
name: sa-qml-optimize-quantum-models
description: "Use when you need to select and diagnose optimization of a quantum or hybrid objective."
---

# Optimize quantum models

## Inputs and scope

Verified gradient/estimator, loss, initialization, shot/noise policy, parameter domains, and budget. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Establish a small deterministic baseline before introducing sampling or aggressive optimizers.
2. Compare a limited set of justified optimizers or learning rates on development evidence, accounting for calls rather than epochs alone.
3. Log objective, gradient norms, parameter displacement, circuit/shot counts, and failures.
4. When stalled, distinguish implementation errors, noisy gradients, scaling, and a genuinely flat objective before changing the ansatz.
5. Save selected parameters and verify predictions after reload; evaluate on untouched data.

## Checks and failure handling

- SPSA and stochastic methods need repeated-run uncertainty and fair estimator cost accounting.
- Do not select successful seeds or interpret a low training loss as generalization.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Optimization recipe, complete trial log, diagnosis, selected checkpoint, and held-out results. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
