---
name: sa-mlt-evaluate-finite-posterior-risk
description: "Use when you need to calculate exact risks for finite randomized predictors and test sample-dependent selection."
---

# Evaluate finite posterior risk

## Inputs and scope

Prior/posterior construction, bounded or tail-controlled loss, sample process and target bound. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define a finite hypothesis set, finite observation space, bounded loss and explicit probability tables.
2. Calculate population and empirical risks and the risk of each supplied randomized predictor by exact finite sums.
3. Compare fixed and sample-selected predictors using the same sample-generation contract.
4. Construct memorization and selection examples that distinguish pointwise from simultaneous statements.
5. Verify normalization and every finite-sum identity with exact rational arithmetic; retain a readable derivation and the calculated tables.

## Checks and failure handling

- Verify all probabilities are nonnegative and sum to one.
- Keep posterior-averaged risk distinct from deterministic prediction risk.

## Deliverable

Exact risk tables, selection examples and checked finite-sum identities. Record the executed evidence and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
