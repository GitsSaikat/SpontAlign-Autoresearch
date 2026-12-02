---
name: sa-adapt-openpi
description: "Use when you need to prepare, tune, convert, or serve an OpenPI vision-language-action policy."
---

# Adapt and serve OpenPI policies

## Inputs and scope

Model family/runtime, dataset episodes, observation/action schema, normalization statistics, and deployment target. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Match repository revision, checkpoint, backend, and transform configuration.
2. Inspect episode boundaries, image/state/action keys, coordinate conventions, and training-only normalization statistics.
3. Run a short training or inference job and verify action chunk shapes, scale, and horizon.
4. If converting checkpoints, compare source/target policy outputs on fixed observations before serving; validate in simulation before any separately authorized physical execution.

## Checks and failure handling

- Check robot/dataset embodiment mapping and denormalization.
- Preserve normalization and transforms with the checkpoint; a responsive server does not establish safe or successful control.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Dataset/transform manifest, training or serving recipe, conversion checks, and bounded rollout results. Record the checks executed and their evidence.

## Resources

- [references/checkpoints-and-env-map.md](references/checkpoints-and-env-map.md)
- [references/config-recipes.md](references/config-recipes.md)
- [references/pytorch-gotchas.md](references/pytorch-gotchas.md)
- [references/remote-client-pattern.md](references/remote-client-pattern.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/training-debugging.md](references/training-debugging.md)
