---
name: sa-train-openrlhf
description: "Use when you need to build or troubleshoot an OpenRLHF preference or online RL pipeline."
---

# Train with OpenRLHF

## Inputs and scope

Training stage, policy/reference/reward models, data schemas, Ray resources, and evaluation protocol. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose the required stages rather than launching a full RLHF pipeline by default; validate each dataset schema.
2. Allocate actor, critic, reference, reward, and rollout resources explicitly with supported colocation settings.
3. Test reward scores, chosen/rejected order, token masks, and actor/rollout consistency on a small batch.
4. Run bounded updates and verify checkpoint reload with optimizer, scheduler, and policy identities.

## Checks and failure handling

- Separate learned reward improvements from independently evaluated task quality.
- Track KL, reward scale, critic diagnostics where applicable, and completion-length shifts; inspect resource deadlocks before changing algorithms.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Stage-specific recipe, resource map, reward/mask audits, checkpoint record, and held-out quality report. Record the checks executed and their evidence.

## Resources

- [references/algorithm-comparison.md](references/algorithm-comparison.md)
- [references/custom-rewards.md](references/custom-rewards.md)
- [references/hybrid-engine.md](references/hybrid-engine.md)
- [references/multi-node-training.md](references/multi-node-training.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
