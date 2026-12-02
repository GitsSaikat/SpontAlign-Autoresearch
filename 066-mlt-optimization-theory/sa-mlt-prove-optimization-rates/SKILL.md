---
name: sa-mlt-prove-optimization-rates
description: "Use when you need to turn local inequalities into a justified rate with exact dependence on all relevant parameters."
---

# Prove finite-time optimization rates

## Inputs and scope

Update rule, descent/potential lemmas, initial condition and target metric. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Derive a scalar recursion or telescoping inequality with explicit constants.
2. Prove the rate under the actual smoothness, strong-convexity, PL or other assumptions.
3. Distinguish last, best, averaged and randomly selected iterate guarantees.
4. Translate accuracy to iteration count and separately account for per-iteration computational costs.
5. Compare equality/worst-case families and record whether the bound is valid, tight or merely numerically suggested.

## Checks and failure handling

- An iteration bound is not automatically runtime complexity.
- An O(1/k) objective gap does not directly imply the same rate in parameter distance.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A finite-time theorem with constants, output rule, assumptions and tightness status. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
