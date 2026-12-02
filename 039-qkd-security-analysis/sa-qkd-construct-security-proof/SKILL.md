---
name: sa-qkd-construct-security-proof
description: "Use when you need to connect a QKD implementation to a valid security argument and identify missing obligations."
---

# Construct a QKD proof obligation map

## Inputs and scope

Protocol description, observed statistics, target failure parameters, and candidate primary theorem. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define correctness, secrecy distance, abort, transcript, Eve system, and the precise key output.
2. State reduction steps from physical observations to phase error or conditional entropy, with theorem assumptions for each.
3. Account for parameter-estimation failure, reconciliation leakage, verification, smoothing, privacy amplification, and authentication.
4. Check dimensions, conditioning, rounding, and finite-versus-asymptotic substitutions on tiny cases.
5. Classify each step as proved, numerically bounded, assumed, or unresolved; seek a counterexample to the weakest link.

## Checks and failure handling

- Adding epsilon terms is valid only when justified by the selected composition theorem.
- A positive optimizer objective is not a rigorous lower bound without its certification step.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Proof dependency graph, security ledger, explicit gaps, and defensible claim. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
