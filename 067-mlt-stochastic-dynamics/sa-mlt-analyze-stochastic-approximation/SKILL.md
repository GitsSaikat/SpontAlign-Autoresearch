---
name: sa-mlt-analyze-stochastic-approximation
description: "Use when you need to study limiting behavior of noisy iterative approximation with justified stability conditions."
---

# Analyze stochastic approximation

## Inputs and scope

Iterative recursion, drift, noise, step schedule and candidate fixed point. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify equilibrium or solution set and derive a valid drift condition.
2. Check step-size summability, noise control and boundedness/stability of iterates.
3. Select a stochastic approximation theorem with matching assumptions from primary theory or compatible FormalML sources.
4. Separate finite-time rates from asymptotic convergence and identify what is proved about iterates versus values.
5. Challenge nonunique equilibria, biased noise and unstable trajectories.

## Checks and failure handling

- The FormalML export describes Dvoretzky formalization but does not include its complete proof sources.
- A decreasing learning rate by itself does not establish convergence.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A stochastic-approximation hypothesis map, convergence result and remaining formal dependencies. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
