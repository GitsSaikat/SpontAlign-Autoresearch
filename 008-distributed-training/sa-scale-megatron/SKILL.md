---
name: sa-scale-megatron
description: "Use when you need to plan or debug Megatron-Core model parallel training."
---

# Scale training with Megatron-Core

## Inputs and scope

Model shape, Megatron revision, checkpoint format, interconnect, and available rank topology. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map tensor, pipeline, context, expert, and data parallel groups using the selected implementation's supported combinations.
2. Verify hidden dimensions, attention heads, layers, and expert counts satisfy partition constraints.
3. Prepare a small data/tokenizer shard and run a short launch with explicit global token batch and precision.
4. Test checkpoint conversion and restart before increasing topology or enabling additional fused kernels.

## Checks and failure handling

- Check pipeline stage balance, rank-local batch semantics, and collective consistency.
- Compare throughput at equal useful token budgets and report communication/checkpoint overhead rather than only peak utilization.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Parallelism map, launch recipe, divisibility audit, checkpoint test, and measured scaling report. Record the checks executed and their evidence.

## Resources

- [references/benchmarks.md](references/benchmarks.md)
- [references/parallelism-guide.md](references/parallelism-guide.md)
- [references/production-examples.md](references/production-examples.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/training-recipes.md](references/training-recipes.md)
