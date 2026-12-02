---
name: sa-cc-analyze-parallel-oracle-costs
description: "Use when you need to expose work, depth, communication, and oracle costs hidden by a sequential operation count."
---

# Analyze parallel and oracle complexity

## Inputs and scope

Parallel or oracle algorithm, computation graph, access model and resource limits. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define processors, synchronization, memory, communication and oracle access precisely.
2. Derive total work and critical-path depth separately; include preprocessing and data movement.
3. Bound oracle calls and state whether an oracle implementation is charged or abstract.
4. Identify uniformity and representation assumptions required to construct the computation family.
5. Compare serial simulation and realistic resource-limited execution, and mark specialized lower-bound theory requiring external evidence.

## Checks and failure handling

- Low depth need not imply low total work.
- Treating an expensive subroutine as a unit-cost oracle changes the theorem.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A multidimensional resource analysis and explicit model-transfer limits. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
