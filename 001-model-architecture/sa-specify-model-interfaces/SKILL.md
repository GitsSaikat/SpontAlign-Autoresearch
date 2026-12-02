---
name: sa-specify-model-interfaces
description: "Use when you need to define replaceable model contracts for research comparisons."
---

# Specify model interfaces

## Inputs and scope

Input/output modalities, tensor or record schema, task semantics, and candidate implementations. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify shapes, units, dtypes, missing values, and batch/state semantics.
2. Define initialization, training, prediction, serialization, and reset responsibilities only where needed.
3. Implement a minimal reference and contract examples.
4. Exercise a second implementation through the same task/evaluation path.

## Checks and failure handling

- Check that adapters do not silently alter labels, units, or information available to a model.
- Avoid an abstraction with no actual interchange requirement.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Interface contract, reference examples, and compatibility checks. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
