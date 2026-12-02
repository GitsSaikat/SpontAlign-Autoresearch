---
name: sa-mlt-specify-probability-contract
description: "Use when you need to make stochastic learning statements valid under explicit measurability integrability and conditioning assumptions."
---

# Specify probability and expectation contracts

## Inputs and scope

Random variables/processes, sample generation, filtration and candidate probability statement. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define probability spaces, laws, kernels, sigma-algebras and any filtration.
2. State independence, conditional independence or adaptedness precisely.
3. Check measurability and integrability before exchanging sums, limits, derivatives and expectations.
4. Distinguish almost-sure, in-probability, mean and high-probability claims.
5. Construct dependent or heavy-tailed edge cases and verify each measure-theoretic lemma used in the argument.

## Checks and failure handling

- Conditional mean-zero noise is weaker than independent noise.
- Infinite expectations and null-set conventions can invalidate informal algebra.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A probability contract and list of justified exchanges and unresolved hypotheses. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
