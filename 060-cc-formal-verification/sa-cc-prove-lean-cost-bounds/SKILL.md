---
name: sa-cc-prove-lean-cost-bounds
description: "Use when you need to formalize a justified algorithm-cost theorem in Lean using explicit cost functions and mathlib asymptotics."
---

# Prove Lean cost and asymptotic bounds

## Inputs and scope

Algorithm, cost semantics, desired statement and pinned Lean/mathlib project. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define a costed algorithm or a separately justified cost recurrence and specify its input length.
2. Prove functional correctness and establish the relationship between execution and the cost function.
3. Use induction or well-founded reasoning for the bound; keep termination obligations separate from quantitative ones.
4. Apply installed mathlib asymptotic lemmas with explicit filters and side conditions.
5. Compile the final theorem without placeholders, inspect axioms and connect its formal statement to the original claim.

## Checks and failure handling

- A termination_by argument does not prove polynomial runtime.
- Exclude sorry, admit or unintended axioms from a fully checked claim.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A clean Lean project, theorem statement, cost-adequacy proof and trust report. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
