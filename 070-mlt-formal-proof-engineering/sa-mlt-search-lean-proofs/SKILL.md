---
name: sa-mlt-search-lean-proofs
description: "Use when you need to conduct bounded state-aware proof search through a compatible Lean interface."
---

# Search Lean proofs programmatically

## Inputs and scope

Pinned Lean project, precise theorem, permitted interface and proof-search budget. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Calibrate Pantograph or another verified interface on a tiny theorem and inspect the supported protocol.
2. Capture goal state, local context and environment identity before branching.
3. Propose tactics or intermediate lemmas and apply them in isolated states, preserving errors and dependencies.
4. Use Aesop or arithmetic tactics where their prerequisites match; cap depth, time and branching.
5. Reassemble the successful proof as standalone source and rebuild it, ensuring no open goals, placeholders or unintended assumptions.

## Checks and failure handling

- A completed subgoal is not a completed original theorem.
- Proof states from different environments cannot be merged without checking their declarations and assignments.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A standalone checked proof or bounded failed-search trace with the decisive unresolved obligation. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
