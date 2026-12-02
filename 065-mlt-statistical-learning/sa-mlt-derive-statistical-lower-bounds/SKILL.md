---
name: sa-mlt-derive-statistical-lower-bounds
description: "Use when you need to prove a scoped statistical lower bound or no-free-lunch statement for a defined learner class."
---

# Derive statistical impossibility bounds

## Inputs and scope

Decision/estimation problem, sample information, loss and candidate hard family. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Fix the estimator/learner class and the minimax or distribution-specific quantifier order.
2. Construct valid hard distributions or hypotheses and compute their distinguishability.
3. Choose an appropriate testing, packing or no-free-lunch argument and select the required lemmas from the bundled references.
4. Bound information and translate testing difficulty to the target loss.
5. Check that restrictions and constants match the upper-bound comparison and do not exclude relevant learners accidentally.

## Checks and failure handling

- No-free-lunch theorems do not forbid learning under structural distribution assumptions.
- Failure of one learner is not a lower bound for all learners.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A hard family, lower-bound derivation and exact scope of impossibility. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
