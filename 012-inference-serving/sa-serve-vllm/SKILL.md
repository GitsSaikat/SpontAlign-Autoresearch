---
name: sa-serve-vllm
description: "Use when you need to configure, debug, or benchmark vLLM offline or API inference."
---

# Serve models with vLLM

## Inputs and scope

Model/tokenizer, installed vLLM/backend, device topology, context limits, and workload/service targets. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Check supported model and quantization paths; size weight memory and KV cache separately.
2. Configure parallelism, batching, generation controls, and templates explicitly.
3. Validate offline/API parity, streaming completion, cancellation, and error responses on representative requests.
4. Run bounded load tests with warmup and raw request timings, tracking queue, prefill, decode, and failures.

## Checks and failure handling

- Check backend-imposed token limits and actual request truncation behavior.
- Report measured throughput/tail latency without universal performance thresholds; verify correctness after every kernel or quantization change.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Launch/client recipe, correctness cases, workload manifest, and latency/throughput/memory report. Record the checks executed and their evidence.

## Resources

- [references/optimization.md](references/optimization.md)
- [references/quantization.md](references/quantization.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/server-deployment.md](references/server-deployment.md)
- [references/troubleshooting.md](references/troubleshooting.md)
