---
name: sa-qml-quantify-shot-uncertainty
description: "Use when you need to assess sampling error and allocate measurement repetitions in QML."
---

# Quantify finite-shot uncertainty

## Inputs and scope

Observable eigenvalues, count/sample records, measurement settings, independent runs, and precision goal. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Compute estimates and uncertainty using the actual bounded observable or outcome distribution.
2. Separate per-circuit shot noise, random initialization, dataset variation, and device drift rather than pooling them as independent rows.
3. Use exact simulation to calibrate coverage and variance on small known cases.
4. Compare shot allocations under a fixed total budget, including gradients, calibration, and repeated mitigation circuits.
5. Report intervals, failed estimates, and sequential stopping rules without repeatedly inspecting final-test labels.

## Checks and failure handling

- For Pauli outcomes use variance (1 minus expectation squared) per independent shot; propagate uncertainty through downstream estimators.
- Adaptive stopping and postselection require appropriate reporting and may invalidate naive intervals.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Shot ledger, uncertainty decomposition, coverage checks, and a frozen allocation/stopping plan. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
