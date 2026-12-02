---
name: sa-serve-llamacpp
description: "Use when you need to run or benchmark GGUF inference using llama.cpp."
---

# Serve models with llama.cpp

## Inputs and scope

GGUF identity, runtime/build revision, device backend, context/cache budget, and request pattern. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Check model architecture and tokenizer metadata against the selected runtime build.
2. Choose CPU/GPU offload, threads, context size, and KV-cache settings from measured memory constraints.
3. Test tokenization, chat template, stop sequences, and streaming with a short local inference request.
4. Benchmark representative prompt/completion lengths and concurrency; bind services according to the authorized access scope.

## Checks and failure handling

- Separate prompt processing from token generation and include cache effects explicitly.
- Verify model outputs after changing quantization, backend, or template; do not assume all GGUF files are compatible.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Build/launch recipe, template checks, memory profile, and prompt/decode latency measurements. Record the checks executed and their evidence.

## Resources

- [references/optimization.md](references/optimization.md)
- [references/quantization.md](references/quantization.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/server.md](references/server.md)
