---
name: sa-validate-data-contracts
description: "Use when you need to define and check reusable dataset schemas and invariants."
---

# Validate research data contracts

## Inputs and scope

Dataset schema, units, missing-value conventions, identifiers, and intended analyses. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify field types, ranges, units, relationships, and legitimate missingness.
2. Validate a sample then the complete dataset with bounded error reporting.
3. Track transformations and rejected records through stable source IDs.
4. Version schema changes and test downstream loaders on representative cases.

## Checks and failure handling

- Check cross-field and temporal invariants beyond individual types.
- Preserve raw records instead of silently coercing invalid values.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Data contract, validation report, rejected IDs, and schema migration notes. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
