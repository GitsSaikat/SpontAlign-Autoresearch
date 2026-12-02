---
name: sa-model-tabular-data-catboost
description: "Use when you need to test tabular prediction hypotheses with CatBoost."
---

# Model tabular data with CatBoost

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the prediction target, decision time, independent unit, utility metric and simple baseline.
2. Build a documented Pool with explicit numerical/categorical fields, label availability and group/time-aware development splits.
3. Fit a bounded classifier or regressor search, selecting early stopping and parameters within development data.
4. Audit leakage, missing values, class/target prevalence and performance across meaningful groups; treat feature attribution as model explanation.
5. Freeze preprocessing and the selected model before independent evaluation; compare practical effects and retain the strongest supported predictive conclusion.

6. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). Compare CatBoost with XGBoost and LightGBM only under matched information, split, tuning and compute budgets. Freeze early-stopping choices on development data and independently assess practical utility and group outcomes.

## Checks and failure handling

- Target-derived categorical statistics must respect training/evaluation separation. Feature importance or SHAP does not identify causal effects.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A tabular prediction study, frozen model and leakage-aware evaluation record. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
