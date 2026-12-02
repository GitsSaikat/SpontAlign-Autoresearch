---
name: sa-migrate-tokenizer-model
description: "Use when you need to plan a tokenizer change without silent model incompatibility."
---

# Migrate tokenizer and model together

## Inputs and scope

Old/new vocabularies, model embeddings/head, special tokens, checkpoint, and downstream consumers. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map stable, added, removed, and reassigned token IDs.
2. Define embedding/output-head initialization and any required adaptation training.
3. Update preprocessing, templates, caches, and serialization as one versioned change.
4. Reload and compare encoding, generation, and task quality before deployment.

## Checks and failure handling

- Never reuse old encoded datasets with changed token IDs without conversion.
- Preserve the original checkpoint and rollback path.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Migration map, converted artifacts, regression results, and rollback instructions. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
