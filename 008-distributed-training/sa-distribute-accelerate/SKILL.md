---
name: sa-distribute-accelerate
description: "Use when you need to adapt a PyTorch training workflow using Hugging Face Accelerate."
---

# Distribute training with Accelerate

## Inputs and scope

Working single-device loop, installed version, launch topology, precision, and accumulation policy. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Record baseline loss and optimizer behavior before introducing distributed wrapping.
2. Prepare model, optimizer, scheduler, and loaders through the supported Accelerator interface, with explicit batch semantics.
3. Use the compatible backward, accumulation, clipping, and metric-gathering paths.
4. Save and resume training state across a short launch and compare against the baseline.

## Checks and failure handling

- Exclude duplicated padding samples from evaluation aggregation and verify global effective batch size.
- Check optimizer/scheduler updates occur once per intended update, including incomplete accumulation windows.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Launch configuration, modified loop, batch/metric audit, and checkpoint-equivalence results. Record the checks executed and their evidence.

## Resources

- [references/custom-plugins.md](references/custom-plugins.md)
- [references/megatron-integration.md](references/megatron-integration.md)
- [references/performance.md](references/performance.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
