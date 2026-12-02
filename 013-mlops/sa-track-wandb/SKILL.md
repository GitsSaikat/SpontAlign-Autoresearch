---
name: sa-track-wandb
description: "Use when you need to configure or audit Weights & Biases experiment tracking."
---

# Track research runs with W&B

## Inputs and scope

Project/run destination, online/offline policy, artifact permissions, and metric definitions. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Set stable run identities, groups, protocol references, and configuration before recording metrics.
2. Define step axes explicitly and log model/data artifacts with version identifiers and lineage.
3. Test interrupted-run resume and offline synchronization on a small example.
4. Export raw metrics and artifact metadata so conclusions remain inspectable without the hosted dashboard.

## Checks and failure handling

- Review automatic code, environment, model, and media uploads against the authorized sharing scope.
- Verify artifact upload completion and distinguish aliases from immutable artifact versions.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Tracking/privacy configuration, run/artifact IDs, resume/sync checks, and portable results. Record the checks executed and their evidence.

## Resources

- [references/artifacts.md](references/artifacts.md)
- [references/integrations.md](references/integrations.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/sweeps.md](references/sweeps.md)
