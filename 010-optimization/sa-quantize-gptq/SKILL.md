---
name: sa-quantize-gptq
description: "Use when you need to run or evaluate GPTQ post-training weight quantization."
---

# Quantize models with GPTQ

## Inputs and scope

Supported quantizer/runtime, base model, calibration corpus, grouping settings, and target quality. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect currently supported GPTQ implementations and serialization/kernel compatibility for the chosen model.
2. Establish a baseline and split representative calibration inputs from final evaluation.
3. Quantize with explicit bits, group size, damping, ordering, and excluded modules where supported.
4. Reload the exported weights in the target runtime and evaluate quality and resources across representative workloads.

## Checks and failure handling

- Check calibration sample lengths, padding, and model context limits.
- Report calibration variation and fallback kernels; preserve the base checkpoint rather than overwriting it.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Quantizer/environment record, calibration manifest, export/reload evidence, and comparative metrics. Record the checks executed and their evidence.

## Resources

- [references/calibration.md](references/calibration.md)
- [references/integration.md](references/integration.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
