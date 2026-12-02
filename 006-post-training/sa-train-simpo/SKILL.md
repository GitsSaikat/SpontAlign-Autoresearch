---
name: sa-train-simpo
description: "Use when you need to run or compare reference-free preference optimization using SimPO."
---

# Train with SimPO

## Inputs and scope

Chosen/rejected pairs, model/template revision, preference margin/scaling settings, and held-out prompts. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Validate pair ordering, prompt identity, duplicates, and response-length distributions.
2. Check the version-matched implementation uses the intended length-normalized log probabilities and target margin.
3. Establish a small learning-rate and scaling pilot with frozen evaluation settings and logged preference separation.
4. Compare base and tuned models on preference and independent capability checks with identical decoding.

## Checks and failure handling

- Verify prompt tokens and padding do not contribute to response log probabilities.
- Inspect length bias and capability regression; reference-free training does not remove the need for independent evaluation.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Pair audit, explicit objective/configuration, training diagnostics, and matched quality/regression measurements. Record the checks executed and their evidence.

## Resources

- [references/datasets.md](references/datasets.md)
- [references/hyperparameters.md](references/hyperparameters.md)
- [references/loss-functions.md](references/loss-functions.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
