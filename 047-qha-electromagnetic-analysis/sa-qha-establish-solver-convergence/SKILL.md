---
name: sa-qha-establish-solver-convergence
description: "Use when you need to separate discretization and truncation artifacts from physical hardware effects."
---

# Establish numerical convergence

## Inputs and scope

Baseline solves, target observables, mesh/basis/time parameters, and error tolerance. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify all error controls: mesh/order, geometry approximation, solver tolerance, spectral/time window, domain/PML, and Hilbert cutoff.
2. Choose a controlled refinement ladder and track corresponding modes/states rather than raw indices.
3. Measure changes in the final observable and critical intermediate quantities, including weak couplings or losses.
4. Compare with an analytic/independent reference and test sensitivity to more than one error control.
5. Accept only at the specified tolerance or report a bound/inconclusive result; count failed refinements and actual resources.

## Checks and failure handling

- A tiny eigensolver residual controls the discrete problem, not mesh or model error.
- Apparent stabilization or a single refinement does not prove convergence.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Convergence table, tracking/reference checks, remaining numerical error, and claim gate. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
