---
name: sa-quantize-awq
description: "Use when you need to evaluate activation-aware weight quantization for a supported model/backend."
---

# Quantize models with AWQ

## Inputs and scope

Model/tokenizer revisions, supported AWQ implementation, calibration-only corpus, target hardware, and quality budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Confirm model and kernel support for the chosen implementation; do not assume an older package remains compatible.
2. Freeze disjoint calibration and evaluation samples and establish a full-precision baseline.
3. Quantize with recorded bit width, grouping, zero-point, activation sampling, and export format.
4. Reload through the target serving backend and benchmark representative batches and context lengths.

## Checks and failure handling

- Measure task quality, output drift, peak memory, and latency with identical decoding.
- Report kernel fallback and calibration sensitivity; a smaller weight file does not guarantee faster execution.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Quantization/calibration manifest, reloaded model check, and quality-memory-latency tradeoff table. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
