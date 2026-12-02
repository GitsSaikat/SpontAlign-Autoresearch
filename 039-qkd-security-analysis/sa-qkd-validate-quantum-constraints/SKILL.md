---
name: sa-qkd-validate-quantum-constraints
description: "Use when you need to check mathematical validity of states, measurements, covariance matrices, and optimization constraints."
---

# Validate QKD states and constraints

## Inputs and scope

Density operators/POVMs, observables or covariance matrices, tolerances, and convention. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Verify dimensions, Hermiticity, trace and measurement completeness, with positive-semidefinite tests at declared tolerances.
2. Check expectation values, probability ranges, basis ordering, and announcement/key-map consistency.
3. For CV data, apply the uncertainty relation in the declared quadrature convention and distinguish physicality from a security bound.
4. Test feasibility against measurement uncertainty rather than silently projecting inconsistent data onto a favorable model.
5. Construct boundary and deliberately invalid fixtures; save rejection witnesses and quantify effects of any justified regularization.

## Checks and failure handling

- Clipping negative eigenvalues or probabilities can change the certified problem.
- Numerical tolerance must not become an undeclared adversarial margin.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Constraint validation, invalidity witnesses, conditioning diagnostics, and permissible repairs. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
