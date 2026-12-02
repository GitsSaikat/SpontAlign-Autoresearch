---
name: sa-package-research-environments
description: "Use when you need to create a portable and inspectable execution environment."
---

# Package research environments

## Inputs and scope

Code, dependencies, supported hardware, external assets, licenses, and execution entry points. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Record installed versions and choose a lockfile/container only as required.
2. Separate secrets, large data, and redistributable code/assets.
3. Build in a fresh environment and run a small end-to-end entry point.
4. Document hardware-specific requirements and unresolved external downloads.

## Checks and failure handling

- Do not claim a lockfile guarantees cross-platform numerical identity.
- Verify artifact rights before bundling checkpoints or data.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Environment specification, smoke command/log, asset manifest, and portability limits. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
