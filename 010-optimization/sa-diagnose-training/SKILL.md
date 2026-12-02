---
name: sa-diagnose-training
description: "Use when you need to diagnose convergence or efficiency problems in an ML training loop."
---

# Diagnose training and tune recipes

## Inputs and scope

Training code/configuration, data examples, loss curves, gradient diagnostics, and resource profile. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect labels, normalization, splits, and loss reduction; overfit a tiny batch before a broad search.
2. Verify optimizer parameters, update frequency, accumulation, clipping, and scheduler units.
3. Profile data loading, kernels, synchronization, and memory before changing architecture or precision.
4. Change one diagnosed bottleneck at a time under a matched compute/data budget.

## Checks and failure handling

- Check finite inputs/loss/gradients and compare actual optimizer steps with intended updates.
- Treat scaling-law heuristics and learning-rate rules as hypotheses; use measured baselines rather than universal prescriptions.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Root-cause diagnosis, minimal corrective change, smoke evidence, and matched before/after measurements. Record the checks executed and their evidence.

## Resources

- [references/architecture.md](references/architecture.md)
- [references/biomedical.md](references/biomedical.md)
- [references/domain-specific.md](references/domain-specific.md)
- [references/experiment-loop.md](references/experiment-loop.md)
- [references/optimizers.md](references/optimizers.md)
- [Execution and evidence contract](references/research-contract.md)
- [references/scaling-and-selection.md](references/scaling-and-selection.md)
- [Supporting research guide](references/seed-guide.md)
