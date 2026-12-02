---
name: sa-qml-evaluate-pec
description: "Use when you need to apply or assess Mitiq probabilistic error cancellation with explicit model and sampling overhead."
---

# Evaluate probabilistic error cancellation

## Inputs and scope

Gate-channel characterization, valid operation representations, circuit/observable, executor, and sampling budget. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Verify each ideal operation is represented by the stated signed mixture of implementable noisy operations.
2. Compute quasiprobability normalization and predicted sampling overhead before allocating circuits.
3. Sample signed circuits with recorded randomness and preserve weights, raw outcomes, and repeated-run identities.
4. Validate against a small exact channel model, then test sensitivity to characterization error and drift.
5. Compare raw and PEC estimates at equal total resources, reporting variance as well as bias.

## Checks and failure handling

- PEC assumptions depend on operation/noise representations; do not claim unbiasedness when the characterization is approximate.
- Signed weights are not physical probabilities, and estimator variance can grow rapidly with circuit size.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Representation checks, overhead forecast, weighted execution ledger, and model-mismatch/error analysis. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
