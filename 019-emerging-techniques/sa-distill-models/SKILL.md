---
name: sa-distill-models
description: "Use when you need to train or evaluate a student model using teacher supervision."
---

# Distill models with grounded evaluation

## Inputs and scope

Teacher/student identities, training-only transfer data, target outputs/features, compute budget, and holdout. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose response, probability, feature, or task-level distillation and define the objective mathematically.
2. Verify tokenizer/vocabulary alignment or specify a valid cross-tokenizer transfer method.
3. Generate/cache teacher targets with provenance, decoding, filtering, and privacy constraints.
4. Train a small student baseline and distilled variant under matched budgets and evaluate held-out capability and efficiency.

## Checks and failure handling

- Check temperature/scaling, masked tokens, and teacher errors propagated into targets.
- Separate teacher-query cost, student training cost, and inference savings; do not assume a teacher is ground truth.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Distillation objective/configuration, target manifest, loss checks, and quality/cost comparison. Record the checks executed and their evidence.

## Resources

- [references/minillm.md](references/minillm.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
