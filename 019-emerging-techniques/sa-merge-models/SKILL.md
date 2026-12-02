---
name: sa-merge-models
description: "Use when you need to combine model checkpoints and evaluate merge tradeoffs."
---

# Merge compatible model checkpoints

## Inputs and scope

Source models/base identities, tensor/tokenizer compatibility, merge objective, validation data, and rights. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect architecture, tensor shapes, tokenizer IDs, and base ancestry before choosing a merge method.
2. Define weights, task vectors, sparsification, or search settings using development data only.
3. Merge into a new artifact while preserving every source checkpoint and recording per-tensor exclusions.
4. Reload the merged model and evaluate all relevant source capabilities plus regressions on untouched data.

## Checks and failure handling

- Check embeddings, normalization, dtype, and missing keys rather than accepting a load with silent mismatches.
- Count merge/search trials and report task tradeoffs; averaging weights is not a guarantee of combining capabilities.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Source/merge manifest, compatibility report, load checks, and multi-task quality comparison. Record the checks executed and their evidence.

## Resources

- [references/coefficient-tuning.md](references/coefficient-tuning.md)
- [references/evaluation.md](references/evaluation.md)
- [references/examples.md](references/examples.md)
- [references/methods.md](references/methods.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
