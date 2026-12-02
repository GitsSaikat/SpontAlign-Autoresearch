---
name: sa-shard-pytorch-fsdp2
description: "Use when you need to add or troubleshoot composable FSDP2 sharding in a PyTorch loop."
---

# Shard models with PyTorch FSDP2

## Inputs and scope

PyTorch version, model construction path, device mesh, precision policy, and checkpoint requirement. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Initialize the process group and rank-local device before constructing distributed tensors.
2. Build or materialize parameters through a version-supported path and apply fully_shard bottom-up to selected modules.
3. Construct the optimizer after sharding and use supported clipping, accumulation, and reshard policies.
4. Save/load through compatible distributed checkpoint/state-dict utilities and test a real resumed update.

## Checks and failure handling

- Inspect DTensor parameter placement and verify each optimizer parameter is the sharded parameter actually trained.
- Check full-state export and topology-change recovery separately; do not assume naive model.state_dict serialization is portable.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Mesh/sharding policy, minimal distributed loop, parameter-placement audit, and restart/export evidence. Record the checks executed and their evidence.

## Resources

- [references/pytorch_dcp_async_recipe.md](references/pytorch_dcp_async_recipe.md)
- [references/pytorch_dcp_overview.md](references/pytorch_dcp_overview.md)
- [references/pytorch_dcp_recipe.md](references/pytorch_dcp_recipe.md)
- [references/pytorch_ddp_notes.md](references/pytorch_ddp_notes.md)
- [references/pytorch_device_mesh_tutorial.md](references/pytorch_device_mesh_tutorial.md)
- [references/pytorch_examples_fsdp2.md](references/pytorch_examples_fsdp2.md)
- [references/pytorch_fsdp1_api.md](references/pytorch_fsdp1_api.md)
- [references/pytorch_fsdp2_tutorial.md](references/pytorch_fsdp2_tutorial.md)
- [references/pytorch_fully_shard_api.md](references/pytorch_fully_shard_api.md)
- [references/pytorch_tp_tutorial.md](references/pytorch_tp_tutorial.md)
- [references/ray_train_fsdp2_example.md](references/ray_train_fsdp2_example.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/torchtitan_fsdp_notes.md](references/torchtitan_fsdp_notes.md)
