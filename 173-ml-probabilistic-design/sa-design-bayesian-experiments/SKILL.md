---
name: sa-design-bayesian-experiments
description: "Use when you need to select informative feasible experiments with BoTorch."
---

# Design Bayesian experiments

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the scientific objective, feasible design space, outcome directions, costs, noise and finite experiment budget.
2. Choose a retained surrogate/posterior and acquisition definition; preserve input/output transforms and constraint conventions.
3. Check a tiny known objective and acquisition optimization, including feasibility and candidate shape conventions.
4. Compare sequential or batch proposals with a simple feasible baseline, logging all evaluated candidates, costs and outcomes.
5. Freeze promising candidates before independent confirmation; use the resulting evidence to revise the scientific explanation or next design.

## Checks and failure handling

- Acquisition optimization proposes a model-conditional candidate, not an observed improvement. Fix objective signs and multi-objective reference points before comparing results.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A reproducible experiment-selection record with feasible proposals, observed outcomes and confirmation decisions. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
