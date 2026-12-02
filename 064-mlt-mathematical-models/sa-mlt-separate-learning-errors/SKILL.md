---
name: sa-mlt-separate-learning-errors
description: "Use when you need to derive a risk decomposition that identifies which mechanism a proposed method changes."
---

# Separate estimation optimization and approximation

## Inputs and scope

Population and empirical objectives, predictor class, optimization procedure and comparison target. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define population risk, empirical risk, reference optimum and achieved iterate with compatible domains.
2. Insert intermediate quantities algebraically and retain every signed term or justified inequality.
3. Identify approximation, statistical estimation, optimization and regularization contributions.
4. Bound each component under its own assumptions without double-counting data dependence.
5. Check the decomposition on a finite example and identify the dominant unresolved component.

## Checks and failure handling

- A small training objective alone proves neither small population risk nor a small approximation gap.
- An infimum need not be attained; use epsilon-optimal comparisons where required.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An explicit error decomposition and separate proof obligations for each term. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
