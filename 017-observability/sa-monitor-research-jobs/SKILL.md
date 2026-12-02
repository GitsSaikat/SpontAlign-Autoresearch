---
name: sa-monitor-research-jobs
description: "Use when you need to detect stalled, failed, or over-budget research execution."
---

# Monitor research jobs

## Inputs and scope

Job IDs, expected progress signals, output locations, resource budgets, and response policy. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define health from job status, progress, outputs, and resource use rather than elapsed time alone.
2. Poll or subscribe at a justified interval without launching duplicate jobs.
3. Classify failures and perform only bounded authorized recovery.
4. Record terminal status and reconcile outputs before reporting completion.

## Checks and failure handling

- A heartbeat is not evidence of scientific progress.
- Distinguish slow valid computation from a stall and retain diagnostic context.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Monitoring policy, health records, failure classification, and terminal output status. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
