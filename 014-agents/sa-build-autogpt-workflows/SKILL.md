---
name: sa-build-autogpt-workflows
description: "Use when you need to build or debug an AutoGPT workflow for a bounded task."
---

# Build AutoGPT workflows

## Inputs and scope

Platform versus classic variant, installed revision, workflow inputs, tool permissions, and stop conditions. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify the selected AutoGPT variant and its actual graph/block or agent interfaces.
2. Define typed block inputs/outputs and explicit success, failure, and retry transitions.
3. Run a minimal local workflow with stubbed external actions before supplying real credentials.
4. Add persistent state and bounded execution, testing restart and partial failure without repeating completed side effects.

## Checks and failure handling

- Verify tool outputs are treated as data and each external action stays within the task scope.
- Measure task completion and total cost rather than agent activity or iteration counts.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Workflow definition, tool/data contracts, restart/failure cases, and task-level evaluation. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
