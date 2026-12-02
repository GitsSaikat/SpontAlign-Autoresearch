---
name: sa-quantize-bitsandbytes
description: "Use when you need to use bitsandbytes quantized loading, adapters, or optimizer states."
---

# Quantize with bitsandbytes

## Inputs and scope

Supported device/runtime, model, inference or training objective, compute dtype, and memory budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Check backend support and distinguish weight quantization from optimizer-state quantization.
2. Configure bit width, quantization type, compute dtype, and exclusion modules for the chosen task.
3. Inspect actual loaded parameter types, trainable modules, and memory after a forward/backward smoke run.
4. Save and reload supported artifacts and compare against an unquantized or higher-precision baseline.

## Checks and failure handling

- Verify adapter gradients and do not assume quantized base weights support ordinary full-weight updates.
- Measure optimizer, activation, and KV-cache memory separately from weight storage.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Quantization/optimizer configuration, dtype/gradient audit, reload test, and quality/resource comparison. Record the checks executed and their evidence.

## Resources

- [references/memory-optimization.md](references/memory-optimization.md)
- [references/qlora-training.md](references/qlora-training.md)
- [references/quantization-formats.md](references/quantization-formats.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
