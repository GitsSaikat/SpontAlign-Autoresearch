---
name: sa-study-control-baselines
description: "Use when you need to compare documented RL baselines with Stable-Baselines3."
---

# Study control baselines

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the control task, compatible action space, evaluation return/horizon and environment-transition budget.
2. Select a retained algorithm and policy; verify a tiny environment rollout and the observation/normalization contract.
3. Freeze train/evaluation separation, seeds, reward handling, stopping and model-selection rules before the bounded training comparison.
4. Inspect actual transitions, replay/rollout behavior and learning curves; compare simple and relevant baselines with matched budgets.
5. Evaluate frozen policies on independent seeds with fixed normalization state; report uncertainty over independent runs and the next discriminating control experiment.

## Checks and failure handling

- More evaluation episodes from one trained policy do not replace independent training runs. Preserve terminal semantics and normalization state when saving and restoring.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A controlled RL baseline study with policy/environment identities and independent evaluation. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
