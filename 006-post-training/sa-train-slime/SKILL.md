---
name: sa-train-slime
description: "Use when you need to configure or debug Slime actor/rollout reinforcement learning."
---

# Train with Slime

## Inputs and scope

Slime/model revisions, Megatron and rollout backend versions, reward callable, and cluster resources. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the supported model recipe and conversion requirements before transferring weights between formats.
2. Run a minimal synchronous rollout/reward/update cycle with explicit resource placement.
3. Compare actor and rollout tokenization, log probabilities, sequence masks, and policy versions.
4. Add asynchronous sampling or custom tools only after the baseline works, with bounded concurrency and restart checkpoints.

## Checks and failure handling

- Measure sample staleness and verify weight refresh reaches all rollout workers.
- Record incomplete episodes and reward failures separately; do not interpret rising training reward alone as task improvement.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Version-matched launch recipe, conversion checks, rollout consistency diagnostics, and held-out evaluation. Record the checks executed and their evidence.

## Resources

- [references/api-reference.md](references/api-reference.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
