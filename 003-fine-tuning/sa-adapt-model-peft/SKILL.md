---
name: sa-adapt-model-peft
description: "Use when you need to configure and validate parameter-efficient adapters including LoRA or QLoRA."
---

# Adapt models with PEFT

## Inputs and scope

Base-model revision, module names, adapter method, training data, and memory constraints. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect actual module names before selecting adapter targets; record rank, scaling, dropout, and modules saved.
2. Verify which parameters require gradients and that the optimizer contains precisely the intended trainable parameters.
3. For quantized tuning, prepare the model through the compatible quantization/PEFT path and inspect compute dtype.
4. Train briefly, save the adapter with its base identity, and test reload, disable/switch, and merge only when supported.

## Checks and failure handling

- Confirm nonzero finite adapter gradients and unchanged frozen weights.
- Compare merged and unmerged outputs within tolerance; distinguish adapter size from total inference/training memory.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Adapter configuration, trainable-parameter audit, gradient smoke test, reload comparison, and held-out results. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
