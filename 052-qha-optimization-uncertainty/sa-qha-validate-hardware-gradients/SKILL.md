---
name: sa-qha-validate-hardware-gradients
description: "Use when you need to check parameter derivatives before using them for hardware optimization or inference."
---

# Validate design gradients and sensitivities

## Inputs and scope

Differentiable model or solver, parameter conventions, derivative method and operating point. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define derivatives of physical observables, including units, constraints and parameter transformations.
2. Verify smoothness, mode/state tracking and degeneracy handling before interpreting gradients.
3. Compare supported autodiff/adjoint/analytic gradients to central finite differences over a justified step ladder.
4. Refine basis/mesh/solver tolerances to separate derivative noise from real sensitivity.
5. Use gradients only in their valid domain and test whether the proposed design direction improves a fresh independent evaluation.

## Checks and failure handling

- Eigenvalue sorting or geometry discretization can introduce false discontinuities.
- Finite differences at one step size are not an adequate derivative reference.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Derivative contract, step/refinement comparison, sensitivity interpretation and valid optimization scope. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
