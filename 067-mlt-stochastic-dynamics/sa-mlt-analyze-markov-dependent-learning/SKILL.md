---
name: sa-mlt-analyze-markov-dependent-learning
description: "Use when you need to derive learning guarantees when observations follow a dependent process."
---

# Analyze Markov and dependent data

## Inputs and scope

Transition kernel, initial distribution, observation rule and target statistic. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define kernel, invariant measures and the intended mixing/ergodicity assumptions.
2. Distinguish stationarity from independence and establish which observations are conditioned upon.
3. Select a justified dependence-aware concentration or convergence theorem using additional primary theory.
4. Track burn-in, effective sample arguments and constants without substituting heuristic sample counts for proofs.
5. Construct slow-mixing or nonergodic examples and state dependence of conclusions on initialization.

## Checks and failure handling

- An invariant distribution need not be unique or approached from every initial state.
- IID bounds cannot be reused solely because empirical correlations look small.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A dependence model, justified bound and explicit validated scope. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
