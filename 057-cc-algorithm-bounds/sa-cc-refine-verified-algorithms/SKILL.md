---
name: sa-cc-refine-verified-algorithms
description: "Use when you need to preserve functional correctness and resource bounds while refining an abstract algorithm."
---

# Refine algorithms with cost guarantees

## Inputs and scope

Abstract specification, cost model, refinement relation and target implementation. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State functional and cost specifications separately and identify nondeterministic choices.
2. Define abstraction relations and simulate each concrete operation with a justified cost comparison.
3. Use a compatible NREST or Isabelle refinement environment after checking installed sessions and semantics.
4. Prove loop invariants, termination where required, and composition of refinement costs.
5. Build the final artifact and document the boundary between proved model costs, generated code and actual machine execution.

## Checks and failure handling

- Code generation alone does not certify wall-clock behavior.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A refinement proof chain with replay commands, cost relation and explicit compilation boundary. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
