---
name: sa-cc-derive-loop-bounds
description: "Use when you need to derive a justified runtime bound from loop structure, invariants, and value growth."
---

# Derive loop and invariant bounds

## Inputs and scope

Loop code or transition rules, input domain and cost semantics. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Construct an inductive invariant and a measure that controls iteration counts.
2. Account for nested-loop dependencies and resets instead of multiplying syntactic loop limits.
3. Bound variable growth and operation costs under the invariant.
4. Sum costs over reachable iterations and simplify with justified asymptotics.
5. Challenge tightness using a valid worst-case family and compare exact traces on tiny inputs.

## Checks and failure handling

- A decreasing ranking function needs a step-size or range argument to bound iterations.
- Dependent triangular loops and growing arithmetic require explicit accounting.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

An invariant, iteration-count derivation, cost bound and tightness status. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
