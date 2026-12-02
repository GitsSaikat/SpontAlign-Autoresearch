---
name: sa-mlt-prove-uniform-generalization
description: "Use when you need to bound the population risk of a selected predictor through a justified class-wide argument."
---

# Prove uniform generalization bounds

## Inputs and scope

Hypothesis class, loss, sample model, selection rule and target risk. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State pointwise versus uniform events and fix the learner dependence on the sample.
2. Start with a finite-class union bound or another justified complexity measure.
3. For VC, covering or Rademacher arguments, state the primary theorem actually used and verify its measurability, capacity and probability assumptions.
4. Derive the sample/confidence dependence and track constants and approximation terms.
5. Construct memorization and infinite-capacity examples to challenge applicability.

## Checks and failure handling

- A fixed-hypothesis concentration result cannot be substituted for a uniform bound after ERM.
- Parameter count alone is not a proved capacity bound for an arbitrary architecture.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A class-sensitive generalization theorem or precisely identified missing capacity lemma. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
