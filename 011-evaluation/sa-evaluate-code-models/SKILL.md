---
name: sa-evaluate-code-models
description: "Use when you need to evaluate code generation with a compatible BigCode harness."
---

# Evaluate code-generation models

## Inputs and scope

Model/template, task revision, generation settings, sampling counts, and isolated execution environment. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Separate generation from execution and inspect task-specific prompt and code-extraction rules.
2. Freeze task IDs and generation seeds, saving every completion including malformed outputs.
3. Execute generated code only in an approved isolated environment with network, filesystem, process, and time limits.
4. Aggregate task outcomes and compute pass-at-k only when sample counts and estimator assumptions permit.

## Checks and failure handling

- Distinguish generation errors, harness failures, timeouts, and genuine test failures.
- Report contamination concerns, dependencies, and exact benchmark revision; a container alone is not a complete sandbox.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Task/generation manifest, completion archive, bounded execution logs, and valid aggregate estimates. Record the checks executed and their evidence.

## Resources

- [references/benchmarks.md](references/benchmarks.md)
- [references/custom-tasks.md](references/custom-tasks.md)
- [references/issues.md](references/issues.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
