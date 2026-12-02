---
name: sa-mlt-analyze-stability-generalization
description: "Use when you need to connect replace-one sensitivity of a learning algorithm to a valid risk guarantee."
---

# Analyze stability-based generalization

## Inputs and scope

Algorithm, neighboring-sample relation, loss and optimization/randomization details. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define uniform, expected or another chosen stability notion with exact quantifiers.
2. Couple runs on neighboring datasets and bound their divergence under justified assumptions.
3. Translate parameter sensitivity into loss sensitivity using a valid Lipschitz bound.
4. Apply an appropriate primary stability theorem and separate expected from high-probability guarantees.
5. Challenge repeated data use, nonconvexity, early stopping and unbounded losses.

## Checks and failure handling

- A stable parameter trajectory is not automatically stable population loss.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A stability recursion and scoped generalization result with external theory dependencies. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
