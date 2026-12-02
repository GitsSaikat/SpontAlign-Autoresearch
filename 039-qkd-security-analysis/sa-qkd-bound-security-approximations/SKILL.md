---
name: sa-qkd-bound-security-approximations
description: "Use when you need to measure how truncation, model reduction, and solver errors affect claimed QKD bounds."
---

# Bound QKD numerical approximations

## Inputs and scope

Photon/Fock cutoff, symmetry reduction, numerical precision, or model approximation. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the exact quantity and which direction of bound the approximation must preserve.
2. Identify omitted probability mass, energy tails, constraints, correlations, and numerical residuals.
3. Derive a theorem-backed correction or certify why the reduction is exact; do not infer one from convergence plots.
4. Vary cutoff and precision within budget, using a tiny exact reference or independent implementation where available.
5. Propagate a justified error into the final bound; otherwise label the result heuristic and propose the missing proof/test.

## Checks and failure handling

- A stable sequence of approximate rates does not prove a rigorous lower bound.
- An unbounded CV Hilbert space needs an applicable energy/dimension argument when a finite truncation is used.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Approximation ledger, bounds or unresolved obligations, convergence evidence, and scoped conclusions. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
