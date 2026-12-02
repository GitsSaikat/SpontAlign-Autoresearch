---
name: sa-qha-lock-design-study
description: "Use when you need to prespecify a fair simulation or hardware-design comparison and its claim gate."
---

# Lock a hardware design study

## Inputs and scope

Research question, comparators, geometry/process assumptions, operating points, and compute budget. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the primary observable and normalization, including angular versus cyclic frequency and conditional versus unconditional fidelity.
2. Freeze platform, geometry/material stack, model hierarchy, boundaries/ports, solver, cutoffs, and convergence tolerances.
3. Separate calibration/fitting, optimization, model validation, and fresh confirmation evidence.
4. Specify independent units, uncertainty, all failure/missing-run rules, selection, stopping, and resource limits.
5. Save a protocol hash before evaluation and preserve subsequent amendments instead of overwriting the initial plan.

## Checks and failure handling

- Different effective models or fabrication assumptions can make a nominally matched comparison unfair.
- A solver success status is not a sufficient physical validation criterion.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Versioned study protocol with comparable resources, valid observables, failure rules, and evidence gate. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
