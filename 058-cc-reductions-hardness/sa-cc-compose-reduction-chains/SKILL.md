---
name: sa-cc-compose-reduction-chains
description: "Use when you need to prevent semantic and quantitative errors when chaining known complexity results."
---

# Compose and audit reduction chains

## Inputs and scope

Reduction graph, source theorems, encodings, promises and desired transfer. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Record each edge with its direction, reduction type, validity domain and proved overhead.
2. Check that outputs of one mapping meet the next mapping assumptions.
3. Compose time, size, parameter and error bounds symbolically.
4. Trace class membership and hardness implications separately and expose nonuniform advice or oracle use.
5. Replay a minimal chain independently and report the weakest link or corrected final theorem.

## Checks and failure handling

- A polynomial-size output alone does not prove efficient construction.
- A shared unproved edge invalidates all conclusions depending on it.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A machine-readable reduction graph and derived theorem with complete dependencies. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
