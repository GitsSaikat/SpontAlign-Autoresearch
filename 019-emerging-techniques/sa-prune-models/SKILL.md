---
name: sa-prune-models
description: "Use when you need to apply and evaluate structured or unstructured model pruning."
---

# Prune models and verify efficiency

## Inputs and scope

Model, supported sparsity backend, pruning criterion, calibration/training data, and quality/resource target. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose structured or unstructured sparsity based on the intended execution backend.
2. Establish dense quality and resource baselines and isolate calibration inputs from evaluation.
3. Apply pruning with recorded layer coverage, ratios, and recovery tuning where used.
4. Reload the pruned artifact and benchmark its actual runtime representation rather than only counting zeros.

## Checks and failure handling

- Verify masks persist through saving and optimizer updates.
- Report real memory and latency benefits separately from nominal parameter sparsity, with quality uncertainty and calibration sensitivity.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Pruning/recovery recipe, mask/export checks, and dense-versus-pruned quality/resource report. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/wanda.md](references/wanda.md)
