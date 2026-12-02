---
name: sa-evaluate-llamaguard
description: "Use when you need to integrate or assess a LlamaGuard content-classification model."
---

# Evaluate LlamaGuard classifiers

## Inputs and scope

Exact model revision, supported taxonomy, conversation roles, target language, and labeled evaluation cases. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Load the model-specific conversation template and policy taxonomy rather than reusing category IDs from another release.
2. Define input and output moderation separately and map classifier output to application decisions.
3. Test malformed output, unsupported language, truncation, and runtime failure handling.
4. Calibrate decision thresholds if scores are available and evaluate false positives/negatives by relevant slices.

## Checks and failure handling

- Verify parsed category IDs correspond to the chosen taxonomy and preserve raw classifier responses.
- Report uncertainty and coverage; a safe label is a model prediction, not a guarantee about the content.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Taxonomy/parser configuration, labeled test cases, error-handling behavior, and slice-level classification metrics. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
