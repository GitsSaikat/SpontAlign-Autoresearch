---
name: sa-evaluate-cosmos
description: "Use when you need to reproduce or assess a Cosmos Policy simulation evaluation."
---

# Evaluate Cosmos policies

## Inputs and scope

Policy/repository revisions, simulator suite, task split, assets, observation/action contract, and seed list. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Use the version-matched supported runtime and verify simulator assets/macros and checkpoint compatibility.
2. Freeze task IDs, initial states, camera configuration, horizons, and action semantics before evaluation.
3. Run a short rollout and inspect observations, action ranges, success signals, and videos.
4. Execute the declared rollout set, preserving failures and raw episode records with task/seed identifiers.

## Checks and failure handling

- Check simulator forks, environment resets, action scaling, and policy horizons match the selected recipe.
- Separate reproduced measurements from published numbers and do not infer real-robot performance from simulation success.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Environment/asset manifest, rollout recipe, sanity video/log, and task-level success estimates. Record the checks executed and their evidence.

## Resources

- [references/libero-commands.md](references/libero-commands.md)
- [Execution and evidence contract](references/research-contract.md)
- [references/robocasa-commands.md](references/robocasa-commands.md)
- [Supporting research guide](references/seed-guide.md)
