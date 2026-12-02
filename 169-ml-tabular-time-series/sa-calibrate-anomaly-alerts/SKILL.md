---
name: sa-calibrate-anomaly-alerts
description: "Use when you need to evaluate PyOD score thresholding under explicit alert costs and contamination assumptions."
---

# Calibrate anomaly alerts

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/agent-security-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define what an anomaly means operationally, the independent unit, decision time, available labels and costs of missed versus false alerts.
2. Freeze the scoring model and fit transformations using development data. Verify score direction and the retained PyOD threshold wrapper behavior on a tiny labeled fixture.
3. Compare documented threshold strategies with a simple quantile or labeled validation baseline under a fixed alert budget. Treat contamination settings as assumptions to test.
4. Audit threshold stability across resamples, prevalence shifts, groups and time periods; report precision/recall where labels support them and alert volume otherwise.
5. Freeze the score model and threshold before independent assessment. Preserve unresolved alerts for adjudication and distinguish exploratory outliers from confirmed events.

## Checks and failure handling

- A selected contamination rate does not establish the true anomaly prevalence. High scores are not event probabilities; avoid labeling all unlabeled observations as normal and keep threshold selection separate from final evaluation.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, measured performance and independent scientific confirmation.

## Deliverable

A score and threshold record, sensitivity study, adjudication plan and independently evaluated alert policy. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Study record](templates/study-record.json)
