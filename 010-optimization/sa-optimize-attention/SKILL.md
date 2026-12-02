---
name: sa-optimize-attention
description: "Use when you need to select and benchmark a compatible fused or native attention implementation."
---

# Optimize attention kernels

## Inputs and scope

Reference attention function, masks, dtype, device, tensor layout, and representative sequence lengths. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Try the installed framework's supported native attention path before adding a separate extension.
2. Verify causal masks, padding, dropout, head dimensions, and tensor layouts for the selected backend.
3. Compare forward outputs and backward gradients to the reference with dtype-appropriate tolerances.
4. Warm up, synchronize device timing, and benchmark realistic shapes while recording actual kernel dispatch.

## Checks and failure handling

- Include non-square, padded, and short sequences where relevant.
- State whether compilation and data movement are included; never report an assumed fixed speedup or use a universal numeric tolerance.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Backend selection, equivalence checks, reproducible timing harness, and latency/memory results. Record the checks executed and their evidence.

## Resources

- [references/benchmarks.md](references/benchmarks.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/transformers-integration.md](references/transformers-integration.md)
