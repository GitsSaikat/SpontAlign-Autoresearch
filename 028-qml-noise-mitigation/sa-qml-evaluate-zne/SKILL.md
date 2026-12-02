---
name: sa-qml-evaluate-zne
description: "Use when you need to apply and assess Mitiq zero-noise extrapolation under a fair measurement budget."
---

# Evaluate zero-noise extrapolation

## Inputs and scope

Verified executor, circuit/observable, supported scaling method, scale factors, fit family, and total shots. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose a scaling method compatible with the noise and verify ideal circuit equivalence before collecting scaled results.
2. Freeze scale factors, randomized-fold repeats, extrapolation family, and calibration-only selection rules.
3. Preserve folded circuits after compilation and measure actual depth/call overhead.
4. Collect raw estimates and covariance information; fit the zero-noise value and inspect residuals and sensitivity to factors.
5. Compare mitigated and raw bias, variance, and mean-squared error under equal total shot/circuit budgets against known small-system truth where available.

## Checks and failure handling

- Folding cannot generally scale pure readout error, and extrapolation may increase bias or variance.
- Do not clip out-of-range estimates silently or tune extrapolation on final target truth.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

ZNE protocol, scaled circuits/raw estimates, fit diagnostics, and budget-matched error/uncertainty report. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
