---
name: sa-serve-tensorrt
description: "Use when you need to build or configure TensorRT-LLM inference for supported NVIDIA hardware."
---

# Serve models with TensorRT-LLM

## Inputs and scope

Model revision, target GPUs, CUDA/TensorRT/runtime compatibility, precision, and workload envelope. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Check the official compatibility matrix for the selected release rather than copying historical version pins.
2. Choose a supported runtime/build path and define batch, token, context, and parallelism limits.
3. Build/load the engine or runtime artifact and compare small-sample outputs with a reference implementation.
4. Profile warmup, build cost, prefill, decode, and serving latency at realistic concurrency.

## Checks and failure handling

- Verify quantization scales, tokenizer/template, and hardware-specific engine portability.
- Report build failures and unsupported shapes explicitly; engine compilation success does not prove model equivalence.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Compatibility/build record, engine configuration, equivalence checks, and performance measurements. Record the checks executed and their evidence.

## Resources

- [references/multi-gpu.md](references/multi-gpu.md)
- [references/optimization.md](references/optimization.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/serving.md](references/serving.md)
