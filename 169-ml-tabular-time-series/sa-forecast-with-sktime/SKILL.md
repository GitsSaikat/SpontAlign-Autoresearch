---
name: sa-forecast-with-sktime
description: "Use when you need to compare time-series explanations through leakage-safe forecasting experiments."
---

# Forecast with sktime

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the forecast target, frequency, cutoff, horizon, available covariates and independent series/group structure.
2. Choose a simple baseline and a retained estimator/pipeline whose input types and update semantics match the task.
3. Construct temporal window splits; fit transformations and tuning within each development origin using only information available then.
4. Evaluate horizon-specific errors and probabilistic scores where appropriate, preserving hierarchy, missingness and refit costs.
5. Freeze the selected approach and compare on later held-out origins; separate forecast improvement from explanations about the generating mechanism.

## Checks and failure handling

- Calendar time, forecast horizon and covariate publication time must agree. Overlapping windows and related series require dependence-aware interpretation.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A reproducible forecasting protocol, rolling-origin results and horizon-specific uncertainty record. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
