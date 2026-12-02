---
name: sa-mlt-explore-performance-estimation
description: "Use when you need to use PEPit to investigate finite-horizon bounds and worst-case structures under explicit function classes."
---

# Explore optimization performance estimation

## Inputs and scope

Algorithm, oracle/function class, horizon, initial radius, performance metric and solver budget. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Encode the exact method and interpolation-compatible function/operator assumptions.
2. Define initial conditions and metric, matching the intended comparison.
3. Run a tiny calibrated PEP using an available solver and retain primal/dual feasibility, residuals and tolerances.
4. Sweep a bounded exploratory grid to propose constants, sharp examples or potential coefficients.
5. Separate numerical evidence for fixed horizons from a universal theorem and route promising patterns to exact derivation/certification.

## Checks and failure handling

- An SDP optimum can represent a relaxation; establish exactness before claiming tight worst-case performance.
- Package listings or a solver optimal status do not establish a formally verified theorem.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A reproducible PEP record, numerical bound status and candidate analytic mechanism. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
