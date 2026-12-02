---
name: sa-adapt-openvla-oft
description: "Use when you need to fine-tune or evaluate an OpenVLA-OFT vision-language-action policy."
---

# Adapt OpenVLA-OFT policies

## Inputs and scope

Repository/checkpoint, task suite, action head/chunk configuration, proprioception, normalization, and seeds. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the chosen implementation's action representation and required checkpoint components.
2. Match image processing, state inputs, normalization key, action chunking, and task suite before rollout.
3. Run a small tuning or evaluation job and verify merged adapters/action heads reload together.
4. Freeze the full evaluation matrix and retain episode outcomes and representative videos.

## Checks and failure handling

- Check train/evaluation configuration parity, camera ordering, gripper conventions, and reset behavior.
- Do not transplant success rates across task suites or checkpoint variants; report denominator and failed episodes.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Policy/configuration manifest, reload/parity checks, rollout logs, and task-level evaluation. Record the checks executed and their evidence.

## Resources

- [references/aloha-workflow.md](references/aloha-workflow.md)
- [references/config-troubleshooting.md](references/config-troubleshooting.md)
- [references/libero-workflow.md](references/libero-workflow.md)
- [references/paper-and-checkpoints.md](references/paper-and-checkpoints.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
