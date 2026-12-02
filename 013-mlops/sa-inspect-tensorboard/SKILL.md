---
name: sa-inspect-tensorboard
description: "Use when you need to instrument or diagnose TensorBoard metric and media logging."
---

# Inspect experiments with TensorBoard

## Inputs and scope

Framework/writer, log directory, metric names/units, global-step convention, and run-resume policy. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Assign separate run directories and document optimizer-step versus batch-step axes.
2. Log a small set of diagnostic scalars and representative media/histograms with bounded frequency.
3. Flush and close writers and test how resumed runs handle overlapping or purged steps.
4. Export numerical values for analysis and check visual trends against unsmoothed source data.

## Checks and failure handling

- Verify event files contain the expected steps and distributed writers do not duplicate metrics.
- Treat smoothing as display-only; report uncertainty and comparisons from raw values rather than dashboard screenshots.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Logging patch/configuration, event-file checks, and exported raw metric series. Record the checks executed and their evidence.

## Resources

- [references/integrations.md](references/integrations.md)
- [references/profiling.md](references/profiling.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/visualization.md](references/visualization.md)
