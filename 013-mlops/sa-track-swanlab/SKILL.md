---
name: sa-track-swanlab
description: "Use when you need to configure SwanLab experiment logging in local, offline, or hosted mode."
---

# Track research runs with SwanLab

## Inputs and scope

Installed SwanLab version, storage mode, run identity, metric/media types, and data-sharing scope. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose mode and destination explicitly and inspect the installed resume and artifact interfaces.
2. Log resolved configuration and scalar metrics with units and stable steps; sample media rather than uploading entire datasets.
3. Exercise an interrupted run and confirm resumed logging preserves identity and does not duplicate steps.
4. Export results and link checkpoint metadata to durable files instead of treating a text path as an uploaded checkpoint.

## Checks and failure handling

- Check media dependencies and privacy before cloud synchronization.
- Compare exported metric counts with source logs and record missing/offline synchronization state.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Mode/run configuration, scalar/media sample audit, resume test, and export manifest. Record the checks executed and their evidence.

## Resources

- [references/integrations.md](references/integrations.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/visualization.md](references/visualization.md)
