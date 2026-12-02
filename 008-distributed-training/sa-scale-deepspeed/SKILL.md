---
name: sa-scale-deepspeed
description: "Use when you need to configure or troubleshoot DeepSpeed sharding, offload, and training recovery."
---

# Scale training with DeepSpeed

## Inputs and scope

Working loop, model/optimizer sizes, device and host memory, precision, topology, and installed release. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose the least complex ZeRO stage that meets measured memory needs; add CPU/NVMe offload only after profiling.
2. Resolve microbatch, accumulation, global batch, optimizer, and precision settings in one authoritative configuration.
3. Integrate forward/backward/step through the engine and exercise one update with finite gradients.
4. Save all required partitioned state, resume a short run, and use supported consolidation tools for export.

## Checks and failure handling

- Check parameter initialization and optimizer ownership to avoid duplicating full states or stepping twice.
- Measure host memory, I/O, and communication as well as GPU memory; offload can trade capacity for severe latency.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

ZeRO/offload rationale, validated configuration, memory profile, resume test, and export manifest. Record the checks executed and their evidence.

## Resources

- [references/08.md](references/08.md)
- [references/09.md](references/09.md)
- [references/2020.md](references/2020.md)
- [references/2023.md](references/2023.md)
- [references/assets.md](references/assets.md)
- [references/index.md](references/index.md)
- [references/mii.md](references/mii.md)
- [references/other.md](references/other.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/tutorials.md](references/tutorials.md)
