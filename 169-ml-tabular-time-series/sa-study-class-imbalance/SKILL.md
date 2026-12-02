---
name: sa-study-class-imbalance
description: "Use when you need to compare imbalance treatments without changing the evaluation population."
---

# Study class imbalance

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the target population, class prevalence, error costs, split unit and decision threshold before selecting a sampler.
2. Compare an unchanged-data baseline with documented sampling or balanced-ensemble alternatives inside training folds.
3. Check neighbor-based synthesis against feature types, geometry, group dependence and minority support.
4. Evaluate ranking, calibration and threshold utility on the original held-out distribution; inspect subgroup and rare-class outcomes.
5. Freeze the smallest useful treatment and challenge it under realistic prevalence/cost shifts with an independent evaluation.

## Checks and failure handling

- Resampling before splitting leaks information. A balanced training set does not imply a balanced deployment population or calibrated probabilities.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A fold-safe imbalance comparison with prevalence, calibration and decision-cost results. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
