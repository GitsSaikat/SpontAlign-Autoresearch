---
name: sa-cc-prove-isabelle-resource-bounds
description: "Use when you need to formalize algorithm costs or amortized guarantees with supported Isabelle frameworks."
---

# Prove Isabelle resource bounds

## Inputs and scope

Algorithm specification, cost model, desired theorem and Isabelle/AFP environment. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose the applicable NREST or amortized framework and inspect its definitions and session dependencies.
2. Encode valid states, operations, costs and the correctness invariant.
3. Prove local resource inequalities or refinement relations with all premises explicit.
4. Compose into a whole-algorithm or operation-sequence theorem, retaining initial potential and nondeterministic choices.
5. Build the session, audit skipped oracles and unchecked steps, and state the adequacy boundary to executable code.

## Checks and failure handling

- An AFP HTML rendering does not include every required source theory.
- Separate kernel-checked statements from quick-and-dirty or externally trusted steps.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A successful Isabelle session or bounded failure record, theorem and trusted-assumption list. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
