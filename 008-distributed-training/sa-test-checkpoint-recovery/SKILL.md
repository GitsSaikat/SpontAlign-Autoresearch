---
name: sa-test-checkpoint-recovery
description: "Use when you need to verify research jobs can restart without silently changing the experiment."
---

# Test checkpoint recovery

## Inputs and scope

Job configuration, model/analysis state, optimizer/data position, storage, and recovery scenario. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. List all state needed to resume, including RNG and progress counters where relevant.
2. Save a short run and interrupt at a known boundary.
3. Resume and compare subsequent outputs/updates with an uninterrupted reference.
4. Test missing/partial checkpoint handling and supported topology changes separately.

## Checks and failure handling

- Distinguish warm-start weights from a full resume.
- Reject incomplete checkpoint sets instead of silently starting over.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Recovery checklist, interruption test, state manifest, and supported recovery limits. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
