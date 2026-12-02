---
name: sa-mlt-prove-martingale-learning-lemmas
description: "Use when you need to justify adaptive-learning arguments through filtrations conditional expectations and stopping conditions."
---

# Prove martingale learning lemmas

## Inputs and scope

Adaptive process, filtration, increments, stopping rule and target claim. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Prove adaptedness and integrability before asserting a martingale or supermartingale.
2. Establish the conditional drift and quadratic/tail controls required by the selected theorem.
3. For stopping arguments, verify the precise boundedness or uniform-integrability hypotheses.
4. Derive the learning consequence while retaining null-set and horizon qualifications.
5. Construct optional-stopping and dependence counterexamples; select the theorem available in the recorded environment.

## Checks and failure handling

- A martingale property alone does not imply almost-sure convergence.
- A finite simulation of a stopping rule cannot discharge optional-stopping hypotheses.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A process specification and a theorem with every stopping/convergence hypothesis listed. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
