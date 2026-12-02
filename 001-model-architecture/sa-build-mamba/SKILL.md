---
name: sa-build-mamba
description: "Use when you need to build or compare a selective state-space sequence model with Mamba."
---

# Build Mamba sequence models

## Inputs and scope

Mamba generation, tensor shapes, sequence task, kernel availability, and comparison baseline. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Distinguish Mamba generations and inspect the installed constructor and supported kernels before selecting state and convolution dimensions.
2. Define batch, sequence, and channel axes; implement input projection, sequence mixing, and output mapping without silently changing task semantics.
3. Compare full-sequence and incremental-state inference where supported, resetting state at independent sequence boundaries.
4. Train a small model and benchmark increasing sequence lengths against a matched baseline using identical token budgets and precision.

## Checks and failure handling

- Check finite gradients, padding treatment, and recurrence state isolation.
- Report measured memory, quality, and latency separately; linear sequence scaling does not establish unlimited useful context or a fixed speed advantage.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Minimal model configuration, shape tests, state-equivalence results, and a quality/resource comparison. Record the checks executed and their evidence.

## Resources

- [references/architecture-details.md](references/architecture-details.md)
- [references/benchmarks.md](references/benchmarks.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/training-guide.md](references/training-guide.md)
