---
name: sa-audit-synthetic-data
description: "Use when you need to evaluate generated data before using it as research evidence or training input."
---

# Audit synthetic research data

## Inputs and scope

Generator/model identity, generation process, intended use, real reference data, and rights. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Label synthetic samples and record prompts, seeds, filters, and provenance.
2. Inspect artifacts, duplicates, coverage, and implausible correlations.
3. Keep generated training data separate from independent real evaluation where available.
4. Compare utility and distributional gaps with a real-only baseline under matched budgets.

## Checks and failure handling

- Do not present generated examples as real observations.
- State when no real reference is available and validation remains limited.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Synthetic-data manifest, quality/coverage audit, and utility/validation report. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
