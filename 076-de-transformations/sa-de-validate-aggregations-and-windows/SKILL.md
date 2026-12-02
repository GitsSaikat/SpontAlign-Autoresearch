---
name: sa-de-validate-aggregations-and-windows
description: "Use when you need to derive aggregates and windowed features with correct denominators boundaries and weighting."
---

# Validate aggregations and analytical windows

## Inputs and scope

Record grain, grouping dimensions, event/availability time and target statistic. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the statistic, denominator, weighting, missingness and interval closure.
2. Distinguish row-based from time-based windows and specify ordering/tie behavior.
3. Check aggregation after joins does not double-count entities or exposure.
4. Compare exact hand-computable fixtures and conservation identities.
5. Report how resampling, imputation and window alignment affect interpretation.

## Checks and failure handling

- A mean of subgroup means requires justified weights.
- Rolling features must exclude unavailable future observations.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An aggregation specification, boundary tests and interpretation limits. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
