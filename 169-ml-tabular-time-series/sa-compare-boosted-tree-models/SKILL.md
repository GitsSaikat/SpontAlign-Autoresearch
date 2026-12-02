---
name: sa-compare-boosted-tree-models
description: "Use when you need to compare XGBoost and LightGBM under leakage-aware tabular or ranking protocols."
---

# Compare boosted tree models

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/agent-security-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the prediction decision time, independent unit, target, utility metric and a simple baseline. Match row, group, query or time splits to deployment.
2. Construct training and development data with explicit missing-value, categorical and ranking-group semantics. Check label availability and group disjointness before tuning.
3. Compare documented XGBoost and LightGBM configurations under matched search budgets; choose early stopping and custom objective/metric conventions using development data only.
4. Inspect loss-versus-utility disagreements, calibration, tail and group outcomes, runtime and memory. Use CPU/GPU modes only where documented and compare output tolerances.
5. Freeze preprocessing, selected iteration and model before held-out evaluation. Compare paired effects and practical uncertainty; retain null comparisons and serialize a verified model.

## Checks and failure handling

- Do not compare training scores, unequal tuning effort or differently ordered ranking queries. Custom objectives and metrics must agree on transformed predictions and optimization direction; feature importance does not identify causes.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, measured performance and independent scientific confirmation.

## Deliverable

A budget-matched boosting comparison with a frozen model, leakage audit and independent utility assessment. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Study record](templates/study-record.json)
