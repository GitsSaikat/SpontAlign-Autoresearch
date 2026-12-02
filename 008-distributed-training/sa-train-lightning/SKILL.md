---
name: sa-train-lightning
description: "Use when you need to organize or scale a training workflow with PyTorch Lightning."
---

# Train with PyTorch Lightning

## Inputs and scope

Existing model/data pipeline, optimization schedule, installed version, devices, and validation protocol. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Move model/loss logic into the appropriate module hooks without changing the original objective.
2. Define data splitting and loader ownership explicitly and choose automatic or manual optimization.
3. Configure callbacks, precision, strategy, metric reduction, and checkpoint selection in a reproducible trainer configuration.
4. Fit a small run, reload the selected checkpoint, and evaluate on an untouched test split.

## Checks and failure handling

- Check distributed metric reduction and data sampler behavior, including repeated validation examples.
- Verify resume restores optimizer/scheduler state while inference reload only restores the intended model state.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Module/data configuration, callback settings, baseline-parity check, and reload/evaluation report. Record the checks executed and their evidence.

## Resources

- [references/callbacks.md](references/callbacks.md)
- [references/distributed.md](references/distributed.md)
- [references/hyperparameter-tuning.md](references/hyperparameter-tuning.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
