---
name: sa-cc-define-resource-semantics
description: "Use when you need to connect program execution to the exact time, space, or weighted resource being analyzed."
---

# Define operational resource semantics

## Inputs and scope

Program semantics, target resource, inputs and relevant implementation assumptions. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Instrument semantics with explicit nonnegative costs and identify the charged events.
2. Distinguish total work, recursion depth, peak live memory, cumulative allocation and bit operations.
3. Define composition across calls and loops; for space, model liveness and reuse rather than summing allocations by default.
4. Establish agreement between instrumented and uninstrumented results and an adequacy relation to the intended implementation.
5. Check empty, boundary and nonterminating cases and document unsupported features.

## Checks and failure handling

- Proof-assistant evaluation time is not automatically the runtime of the modeled algorithm.
- Weighted transition costs need justification and guard-wise nonnegativity.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A costed semantics with adequacy obligations and executable tiny traces when feasible. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
