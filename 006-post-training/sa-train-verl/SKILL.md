---
name: sa-train-verl
description: "Use when you need to configure or diagnose a verl distributed reinforcement-learning experiment."
---

# Train with verl

## Inputs and scope

verl revision, actor/critic/reference/rollout setup, reward contract, data files, and device topology. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the selected algorithm and backend configuration schema, including required data fields.
2. Budget actor, rollout, reference, and critic memory and verify resource placement on a small topology.
3. Run a short rollout/update with validated masks, reward ranges, policy identities, and log-probability agreement.
4. Test checkpoint recovery and freeze the held-out evaluation before a full training allocation.

## Checks and failure handling

- Check truncated trajectories, reward exceptions, and asynchronous policy lag explicitly.
- Compare useful completions per unit cost and held-out correctness; a functioning distributed launch is not algorithm validation.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Resolved configuration, resource plan, reward/consistency checks, resume test, and independent evaluation. Record the checks executed and their evidence.

## Resources

- [references/api-reference.md](references/api-reference.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
