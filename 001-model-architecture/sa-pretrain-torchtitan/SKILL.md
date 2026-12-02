---
name: sa-pretrain-torchtitan
description: "Use when you need to configure or troubleshoot PyTorch-native pretraining using TorchTitan."
---

# Pretrain with TorchTitan

## Inputs and scope

TorchTitan revision, model recipe, dataset, cluster topology, and checkpoint storage. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect supported model recipes and the version-matched launch/configuration interface.
2. Define data, tensor, pipeline, and context parallel groups with a valid device-mesh product.
3. Run a small topology with data loading, mixed precision, gradient accumulation, and distributed saving enabled.
4. Resume a saved run and only then expand the mesh while preserving the effective optimization budget.

## Checks and failure handling

- Record global tokens per update and verify ranks neither duplicate nor omit training shards unexpectedly.
- Validate supported resharding behavior before changing topology; do not assume distributed checkpoints are portable across versions.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Launch recipe, resolved mesh and optimization configuration, resume evidence, and throughput/memory profile. Record the checks executed and their evidence.

## Resources

- [references/checkpoint.md](references/checkpoint.md)
- [references/custom-models.md](references/custom-models.md)
- [references/float8.md](references/float8.md)
- [references/fsdp.md](references/fsdp.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
