---
name: sa-mlt-audit-analytic-assumptions
description: "Use when you need to verify smoothness convexity coercivity and domain conditions used by a learning-theory argument."
---

# Audit analytic and geometric assumptions

## Inputs and scope

Function/loss, feasible set, norm, parameter regime and candidate theorem. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State each property on its exact domain and norm, including local versus global constants.
2. Derive derivatives or subgradients with domain, differentiability and boundary conditions explicit.
3. Verify convexity, strong convexity, smoothness and existence claims separately.
4. Construct boundary, singular, unbounded and nonsmooth examples to challenge the assumptions.
5. Propagate corrected constants and assumptions through every dependent lemma.

## Checks and failure handling

- Positive-definite Hessians at sampled points do not prove global strong convexity.
- Smoothness is norm-dependent and can fail outside the chosen region.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An assumption ledger with proofs, counterexamples and affected downstream statements. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
