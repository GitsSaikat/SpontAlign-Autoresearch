---
name: sa-prioritize-informative-studies
description: "Use when you need to choose the next study by decision value and feasibility."
---

# Prioritize informative studies

## Inputs and scope

Competing explanations, current evidence, candidate studies, costs, and project constraints. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State which decision each study could change.
2. List plausible outcomes and how each would update the competing explanations.
3. Rank discrimination, feasibility, resource use, and external value without invented probabilities.
4. Select a minimal informative study and record why alternatives were deferred.

## Checks and failure handling

- Prefer evidence that could refute the favored explanation.
- Treat numeric information-gain estimates as model-dependent assumptions when used.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Ranked study table, decision/outcome map, and next protocol outline. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
