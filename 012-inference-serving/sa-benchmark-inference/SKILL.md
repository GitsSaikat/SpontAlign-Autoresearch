---
name: sa-benchmark-inference
description: "Use when you need to measure inference quality and performance under realistic workloads."
---

# Benchmark inference workloads

## Inputs and scope

Model/runtime, request distribution, concurrency, hardware, quality target, and service boundaries. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze prompt/input/completion lengths and workload arrival pattern.
2. Separate loading, compilation, warmup, queueing, prefill, and decode.
3. Collect repeated per-request timings, errors, memory, and output quality.
4. Compare alternatives under the same workload and report tail latency and failed requests.

5. Include OpenVINO when it matches the target device and retained operation; check preprocessing/output parity and separate compile, warm-up, throughput and tail latency under the same input distribution.

## Checks and failure handling

- Do not compare cached and uncached workloads silently.
- Include client/network overhead only when declared consistently.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Benchmark recipe, raw timings, coverage/failures, and quality-performance table. Record the checks executed and their evidence.

## Resources

- [Updated ML/GPU operation sources](references/source-excerpts.json)
- [Source-use record](references/source-use.json)

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
