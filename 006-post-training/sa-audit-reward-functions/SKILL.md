---
name: sa-audit-reward-functions
description: "Use when you need to test whether a reward measures the intended outcome."
---

# Audit reward functions

## Inputs and scope

Reward code/judge, task rubric, representative completions, and exploitation candidates. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Create correct, wrong, malformed, empty, verbose, and adversarial examples.
2. Inspect component scales, parser behavior, missing values, and error handling.
3. Test agreement with independently labeled outcomes and susceptibility to shortcuts.
4. Freeze reward version and monitor drift separately from task quality.

## Checks and failure handling

- Do not convert evaluator exceptions into arbitrary favorable scores.
- Reward improvement requires independent outcome checks.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Reward test cases, scoring audit, versioned reward contract, and known loopholes. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
