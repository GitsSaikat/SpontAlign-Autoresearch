---
name: sa-qec-build-topological-experiments
description: "Use when you need to construct surface, repetition, or related stabilizer memory circuits with explicit boundaries and observables."
---

# Build topological memory experiments

## Inputs and scope

Code family, logical basis, distance, rounds, connectivity, schedule, and intended noise regime. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify lattice boundaries, data/ancilla placement, check types, initial state, and final logical measurement.
2. Generate a known circuit where available and retain the logical specification separately from tool output.
3. Check noiseless detector determinism, logical observables, round boundaries, and asymmetric single-fault examples.
4. Verify claimed circuit-level distance or identify hook/schedule reductions on small cases.
5. Compare alternate layouts/schedules only with a frozen noise and decoder-information contract.

## Checks and failure handling

- A repetition-code memory protects a restricted error component and is not a general quantum memory.
- Generated distance parameters are inputs, not independent proofs of circuit distance or all-basis protection.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Memory circuit/layout manifest, detector/logical checks, and geometry/schedule validated scope. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
