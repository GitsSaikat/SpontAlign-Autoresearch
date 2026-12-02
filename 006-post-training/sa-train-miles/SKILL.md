---
name: sa-train-miles
description: "Use when you need to configure or debug a Miles distributed reinforcement-learning workflow."
---

# Train with Miles

## Inputs and scope

Miles revision, model family, rollout backend, reward interface, precision, and available topology. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify supported actor, rollout, and weight-transfer interfaces in the chosen revision.
2. Start with a synchronous small run and validate tokenization, reward payloads, and completion masks end to end.
3. Introduce quantization, asynchronous rollout, or specialized kernels one at a time while recording policy versions.
4. Checkpoint training and rollout metadata, then resume a short job before allocating the full budget.

## Checks and failure handling

- Compare rollout and actor log probabilities on matched tokens within declared numerical tolerance.
- Track stale samples, failed reward calls, and precision changes; discard invalid samples explicitly instead of assigning convenient rewards.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Backend compatibility record, launch configuration, policy-version diagnostics, and resume/evaluation evidence. Record the checks executed and their evidence.

## Resources

- [references/api-reference.md](references/api-reference.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
