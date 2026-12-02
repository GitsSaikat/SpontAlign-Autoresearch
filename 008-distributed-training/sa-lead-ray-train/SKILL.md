---
name: sa-lead-ray-train
description: "Use when you need to scale or recover a training job with Ray Train."
---

# Lead training with Ray Train

## Inputs and scope

Worker training function, dataset shards, per-worker resources, scaling configuration, and recovery budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define per-worker initialization and model/data setup without starting nested distributed launchers.
2. Assign shards and worker resources explicitly, preserving the global optimization batch.
3. Report synchronized metrics and checkpoints using the installed Train API, with consistent participation across workers.
4. Interrupt a small job deliberately and verify resumed data position, optimizer state, and run identity.

## Checks and failure handling

- Check for duplicate samples or metrics after worker retries and distinguish worker failure from model divergence.
- Keep checkpoint storage durable and available to replacement workers; a local path is not automatically shared.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Trainer/scaling recipe, shard audit, fault-recovery evidence, and resource/quality measurements. Record the checks executed and their evidence.

## Resources

- [references/multi-node.md](references/multi-node.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
