---
name: sa-evaluate-lm-harness
description: "Use when you need to configure or reproduce an LM Evaluation Harness assessment."
---

# Evaluate language models with LM Eval

## Inputs and scope

Model/tokenizer revision, task definitions, few-shot policy, decoding settings, and evaluation budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect available tasks and freeze task/configuration revisions and sample selection.
2. Verify template rendering, special tokens, answer extraction, and likelihood versus generation scoring.
3. Run a small formatting smoke check, then the declared evaluation without tuning on final results.
4. Save raw predictions, task metrics, uncertainty estimates where meaningful, and backend/environment metadata.

## Checks and failure handling

- Compare models under the same few-shot examples, prompts, and token budgets.
- Check aggregation weights and missing tasks; do not mix limited smoke results with full benchmark scores.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Resolved task recipe, prompt inspection, prediction files, and reproducible metrics with coverage. Record the checks executed and their evidence.

## Resources

- [references/api-evaluation.md](references/api-evaluation.md)
- [references/benchmark-guide.md](references/benchmark-guide.md)
- [references/custom-tasks.md](references/custom-tasks.md)
- [references/distributed-eval.md](references/distributed-eval.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
