---
name: sa-quantize-hqq
description: "Use when you need to evaluate HQQ quantization and backend-specific execution."
---

# Quantize models with HQQ

## Inputs and scope

Base model, target bit widths, grouping/axis choices, supported backend, and evaluation workload. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect supported layer types and backend constraints before selecting quantization settings.
2. Quantize a small representative layer and compare output error before applying a full-model recipe.
3. Record per-module exclusions or mixed-bit assignments and export through the compatible serialization path.
4. Reload and test the actual inference backend with matched quality and timing inputs.

## Checks and failure handling

- Distinguish calibration-free weight conversion from the need for independent quality evaluation.
- Measure numerical error and end-task quality; unsupported kernels may erase memory or latency benefits.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Layer/full-model recipe, export manifest, backend checks, and quality/resource measurements. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
