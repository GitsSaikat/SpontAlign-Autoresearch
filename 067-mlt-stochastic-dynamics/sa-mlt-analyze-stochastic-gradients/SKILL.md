---
name: sa-mlt-analyze-stochastic-gradients
description: "Use when you need to derive stochastic optimization guarantees under an explicit oracle and sampling model."
---

# Analyze stochastic gradient dynamics

## Inputs and scope

Update, filtration, stochastic oracle, step sizes and desired metric. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State conditional bias and variance or tail assumptions relative to the filtration.
2. Derive a conditional one-step recursion with justified expectation exchanges.
3. Choose and validate a step-size schedule and sum deterministic and noise terms.
4. Distinguish expected, high-probability and almost-sure conclusions and specify output selection.
5. Challenge heavy tails, adaptive sampling, correlated noise and constant-step stationary error.

## Checks and failure handling

- Unbiasedness is not independence, and bounded variance is not bounded noise.
- PEPit stochastic package listings do not provide every stochastic theorem or runnable example.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A noise contract, recursion, rate and explicit unsupported cases. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
