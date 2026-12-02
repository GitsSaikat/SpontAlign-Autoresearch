---
name: sa-plot-research-evidence
description: "Use when you need to create accurate, accessible research figures and exact diagrams."
---

# Plot research evidence

## Inputs and scope

Source data and units, analysis specification, figure purpose, output dimensions, and required formats. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Trace every plotted quantity to raw or derived data and choose a chart aligned with the comparison.
2. Compute uncertainty at the correct independent sampling unit and disclose transformations, exclusions, and aggregation.
3. Render vector or high-resolution output with readable labels and accessible colors; build exact diagrams with deterministic drawing tools.
4. Inspect exported figures at final size and verify selected numerical values against source tables.

## Checks and failure handling

- Do not use generated imagery for exact charts or evidence diagrams.
- Check axis baselines, log scales, legends, error bars, and panel alignment; preserve plotting code and figure data.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Figure files, plotting source, underlying data, and numerical/visual inspection record. Record the checks executed and their evidence.

## Resources

- [references/data-visualization.md](references/data-visualization.md)
- [references/diagram-generation.md](references/diagram-generation.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/style-guide.md](references/style-guide.md)
