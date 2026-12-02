---
name: sa-design-intervention-controls
description: "Use when you need to design controls for model-internal causal investigations."
---

# Design intervention controls

## Inputs and scope

Mechanistic claim, candidate intervention, input pairs, observable behavior, and available sites. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the causal contrast and what would refute it.
2. Define clean, corrupted, no-op, random-source, and location controls as appropriate.
3. Separate exploratory site discovery from held-out effect testing.
4. Quantify behavioral effects and sensitivity to intervention distribution.

## Checks and failure handling

- Check source/target token alignment and intervention magnitude.
- Distinguish off-manifold disruption from the proposed mechanism.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Control matrix, frozen test protocol, and interpretation boundaries. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
