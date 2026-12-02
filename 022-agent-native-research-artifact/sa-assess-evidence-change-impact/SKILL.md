---
name: sa-assess-evidence-change-impact
description: "Use when you need to identify outputs affected by changed data, sources, methods, or assumptions."
---

# Assess evidence-change impact

## Inputs and scope

Old/new source or artifact identities, dependency records, analyses, figures, and manuscript claims. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Describe the exact change and identify direct dependents.
2. Traverse downstream analyses, tables, figures, claims, and prose without assuming every dependent changed numerically.
3. Mark affected outputs stale and prioritize required reruns/reviews.
4. Recompute or reassess authorized items and record revised conclusions and remaining stale artifacts.

## Checks and failure handling

- Do not silently overwrite published/frozen evidence.
- Missing dependency links limit completeness and must be reported.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Impact report, stale-output list, revised artifacts, and provenance-preserving change record. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
