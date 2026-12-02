---
name: sa-mlt-validate-differentiable-specifications
description: "Use when you need to connect mathematical derivatives to transformed scientific code without conflating exact and approximate computation."
---

# Validate differentiable specifications

## Inputs and scope

Mathematical function, derivative specification, SciLean environment and implementation. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Pin a compatible SciLean environment separately from incompatible Lean projects.
2. Define domain and differentiability assumptions and inspect the exact transformation being used.
3. Derive the derivative or adjoint relation with shape and inner-product conventions explicit.
4. Separate exact mathematical identities from numerical integration, discretization and approximation errors.
5. Build a small example and compare with an independent analytic derivative; report every missing theorem or unexecuted stage.

## Checks and failure handling

- Automatic differentiation differentiates the implemented computation, which can differ from the intended model.
- SciLean is exploratory; do not infer proof completeness from an example file.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A derivative/specification relation, actual execution record and approximation/trust boundary. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
