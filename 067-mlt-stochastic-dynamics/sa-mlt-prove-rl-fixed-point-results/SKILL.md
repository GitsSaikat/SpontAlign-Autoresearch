---
name: sa-mlt-prove-rl-fixed-point-results
description: "Use when you need to derive Bellman and iteration guarantees under a specified MDP and norm."
---

# Prove reinforcement-learning fixed-point results

## Inputs and scope

MDP, discount, rewards, policy class, Bellman operator and desired guarantee. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define finite or general state/action spaces, reward bounds, transition semantics and discount regime.
2. Prove the operator maps the chosen complete space to itself and is contractive or satisfies an alternative valid property.
3. Derive fixed-point existence, uniqueness and value/policy iteration consequences.
4. Add approximation, sampling or greedy-policy errors explicitly before claiming an algorithmic guarantee.
5. Use compatible CertRL definitions only after retrieving full needed modules; test gamma equal to one and unbounded-reward countercases.

## Checks and failure handling

- A contraction proof for an exact discounted operator does not prove convergence of arbitrary deep Q-learning.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A Bellman/operator theorem with approximation scope, dependencies and clean proof status. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
