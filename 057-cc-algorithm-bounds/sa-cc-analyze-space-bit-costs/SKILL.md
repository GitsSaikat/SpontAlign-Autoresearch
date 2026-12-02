---
name: sa-cc-analyze-space-bit-costs
description: "Use when you need to derive space or bit-complexity bounds that expose costs hidden by operation counting."
---

# Analyze space and arithmetic costs

## Inputs and scope

Algorithm, numeric ranges, allocation/liveness behavior and machine assumptions. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Bound maximum bit length of intermediates and the representation of indices, coefficients and outputs.
2. Choose justified costs for arithmetic primitives and include them in the work recurrence.
3. Model simultaneously live objects, recursion frames and output storage separately from total allocation.
4. Prove growth and liveness invariants and derive time and peak-space bounds.
5. Compare unit-cost and bit-cost statements and search for an input family that separates them.

## Checks and failure handling

- Counting arithmetic operations alone does not prove bit complexity.
- A total-allocation bound may be valid but loose for peak live memory.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

Paired operation-count and bit/space analyses with assumptions and explicit gaps. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
