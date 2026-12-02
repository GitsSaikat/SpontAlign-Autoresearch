---
name: sa-qec-estimate-rare-failures
description: "Use when you need to plan and interpret low logical-error estimates without false zero-error claims."
---

# Estimate rare logical failures

## Inputs and scope

Failure/shot records, sampling/stopping scheme, acceptance/discard policy, and target precision. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the logical-failure event and effective denominator, including discards and any conditioning.
2. For independent fixed-shot binomial data compute appropriate intervals or exact one-sided bounds for zero failures.
3. Distinguish repeat sampling, device/circuit variation, paired comparisons, and adaptive stopping.
4. If importance sampling or splitting is used, specify proposal support, likelihood weights, effective sample diagnostics, and an unbiased-reference check.
5. Stop at the budget/precision boundary and report unresolved upper limits rather than invented decimal accuracy.

## Checks and failure handling

- Zero failures in N fixed independent trials gives an upper bound, not a zero logical rate.
- Do not apply fixed-N binomial intervals automatically to weighted, correlated, or target-error stopped data.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Sampling/weight audit, failure counts, valid bounds/intervals, and precision validated scope. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
