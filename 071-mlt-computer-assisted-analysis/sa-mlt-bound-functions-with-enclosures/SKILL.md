---
name: sa-mlt-bound-functions-with-enclosures
description: "Use when you need to use AutoBound to explore valid regional function inequalities with an explicit numerical trust boundary."
---

# Bound functions with enclosures

## Inputs and scope

JAX-traceable function, region, expansion point/order, supported primitives and precision. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify the mathematical function and the exact region over which the inequality is intended.
2. Audit primitive support and run small analytic limits before the target enclosure.
3. Compute bounded Taylor/enclosure candidates with recorded precision and implementation version.
4. Inspect whether arithmetic and rounding provide a certified enclosure; if not established, retain numerical-candidate status.
5. Check boundary behavior, domain singularities and dimensional limits, then reconstruct the desired inequality through exact or certified reasoning.

## Checks and failure handling

- Interval-style algorithms are not automatically outward-rounded certificates.
- Supported low-dimensional examples do not prove scalable bounds for arbitrary neural networks.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A regional bound report, primitive/rounding audit and certification or formalization plan. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
