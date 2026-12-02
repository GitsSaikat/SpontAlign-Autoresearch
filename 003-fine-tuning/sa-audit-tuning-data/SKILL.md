---
name: sa-audit-tuning-data
description: "Use when you need to validate fine-tuning examples and supervision before training."
---

# Audit fine-tuning data

## Inputs and scope

Dataset, task schema, tokenizer/template, intended supervision, and split manifest. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Check required fields, empty content, duplicates, and source-group overlap.
2. Render examples and inspect role boundaries, image/tool placeholders, and label masks.
3. Measure sequence lengths, truncation, and loss-bearing tokens.
4. Save rejected IDs/reasons and a small approved smoke batch.

## Checks and failure handling

- Do not infer label correctness from schema validity.
- Keep transformations fitted on training data only.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Data audit, rendered/tokenized examples, rejection manifest, and smoke batch. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
