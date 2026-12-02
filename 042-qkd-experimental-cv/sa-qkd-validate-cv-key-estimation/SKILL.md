---
name: sa-qkd-validate-cv-key-estimation
description: "Use when you need to cross-check QOSST or independent CV key-rate calculations against applicable theory."
---

# Validate CV-QKD key estimators

## Inputs and scope

Versioned estimator, covariance/parameters, reconciliation assumptions, and theorem regime. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map input parameters and quadrature/SNU conventions to the exact formula and supported modulation model.
2. Check physicality, log bases, entropy limits, symplectic eigenvalues where relevant, and zero/noise/high-loss cases.
3. Compare to a tiny independent numerical calculation or published benchmark with matching definitions.
4. Propagate calibration and parameter-estimation uncertainty conservatively and distinguish finite-key from asymptotic estimates.
5. Preserve negative/infeasible intermediate results for diagnosis and report zero usable key only through the declared abort rule.

## Checks and failure handling

- Replacing uncertain parameters by favorable central values does not produce a security bound.
- A numerical finite-size correction is valid only under its theorem assumptions.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Estimator/convention audit, reference parity checks, uncertainty propagation, and scoped rate result. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
