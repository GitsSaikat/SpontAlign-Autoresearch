---
name: sa-validate-structured-extractions
description: "Use when you need to evaluate structured extraction beyond schema compliance."
---

# Validate structured extractions

## Inputs and scope

Output schema, annotated source records, field evidence, and missingness policy. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define field-level correctness, acceptable normalization, and abstention criteria.
2. Test outputs against schema and independent semantic/source checks.
3. Measure precision/recall or agreement at appropriate field and record levels.
4. Inspect unsupported values, missing fields, and retry-induced changes.

## Checks and failure handling

- Separate valid JSON from correct facts.
- Preserve uncertainty and avoid inventing required values.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Extraction evaluation set, structural/semantic metrics, and error taxonomy. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
