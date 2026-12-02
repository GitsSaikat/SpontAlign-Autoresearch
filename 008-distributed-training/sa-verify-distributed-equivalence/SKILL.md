---
name: sa-verify-distributed-equivalence
description: "Use when you need to compare single-worker and distributed training semantics."
---

# Verify distributed equivalence

## Inputs and scope

Reference loop, distributed loop, fixed small data, seeds, and numerical tolerance. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Match effective batch, loss reduction, optimizer steps, and precision.
2. Compare gradients and one update on deterministic small inputs.
3. Inspect sampler partitions and evaluation aggregation including padding/remainders.
4. Compare short trajectories and explain expected floating-point differences.

5. For distributed control learning, check agent/environment step accounting, batch composition, policy lag and collector-weight synchronization before comparing resource topologies.

## Checks and failure handling

- Do not require bitwise equality for nondeterministic collectives.
- Count samples and optimizer updates explicitly.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Equivalence harness, sample/update audit, and numerical discrepancy report. Record the checks executed and their evidence.

## Resources

- [Updated ML/GPU operation sources](references/source-excerpts.json)
- [Source-use record](references/source-use.json)

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
