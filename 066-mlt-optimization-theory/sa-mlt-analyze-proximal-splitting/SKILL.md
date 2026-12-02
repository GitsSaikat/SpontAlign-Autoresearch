---
name: sa-mlt-analyze-proximal-splitting
description: "Use when you need to derive convergence guarantees for composite objectives or monotone-operator algorithms."
---

# Analyze proximal and splitting methods

## Inputs and scope

Operators/functions, domain, update, proximal oracles and error model. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State properness, closedness, convexity, monotonicity and existence requirements separately.
2. Define resolvent/proximal steps and the norm in which they are computed.
3. Derive firm-nonexpansiveness or another applicable inequality with explicit assumptions.
4. Include inexact subproblem error and translate residual convergence into the intended solution criterion.
5. Test nonunique solutions and incompatible domains; verify the operator conditions with the supplied definitions.

## Checks and failure handling

- An exact proximal oracle can hide substantial computational cost.
- Residual decay alone need not yield an objective-gap bound without an additional theorem.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An operator contract, local inequalities and scoped convergence/complexity statement. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
