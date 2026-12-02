---
name: sa-mlt-derive-descent-inequalities
description: "Use when you need to establish the local inequality that explains an optimization algorithm mechanism."
---

# Derive descent and one-step inequalities

## Inputs and scope

Update equation, objective class, oracle model, norm and step-size domain. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Expand one update using exact algebra and the appropriate smoothness/convexity inequality.
2. Track oracle bias, noise, projection, approximation and rounding terms explicitly.
3. Derive a step-size region that makes the desired decrease valid.
4. Test equality cases, zero curvature and boundary step sizes on simple quadratics.
5. Identify the residual terms that must telescope or be controlled in a full convergence proof.

## Checks and failure handling

- A descent inequality in function values does not establish convergence of iterates.
- Local smoothness requires a proof that iterates remain in the region.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A checked or mathematically argued one-step lemma with explicit domain and residuals. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
