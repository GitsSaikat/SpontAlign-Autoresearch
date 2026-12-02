---
name: sa-extend-context
description: "Use when you need to adapt or assess long-context processing beyond a baseline configuration."
---

# Extend and evaluate model context

## Inputs and scope

Model/position-encoding revision, target lengths, memory budget, training strategy, and long/short-context tests. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect supported position scaling, windowing, or attention changes and record the original context configuration.
2. Establish short-context quality and resource baselines before extension.
3. Apply the selected method with explicit training/calibration data and length distribution.
4. Evaluate increasing lengths, information positions, multi-hop dependencies, and short-context regression.

## Checks and failure handling

- Check actual truncation, positional indices, cache memory, and padding behavior.
- Distinguish accepting a long input from using its distant information; retrieval-only tests do not establish general long-context reasoning.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Context-change recipe, length/position evaluation matrix, and quality/memory/latency measurements. Record the checks executed and their evidence.

## Resources

- [references/extension_methods.md](references/extension_methods.md)
- [references/fine_tuning.md](references/fine_tuning.md)
- [Execution and evidence contract](references/research-contract.md)
- [references/rope.md](references/rope.md)
- [Supporting research guide](references/seed-guide.md)
