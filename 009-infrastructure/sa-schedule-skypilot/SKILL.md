---
name: sa-schedule-skypilot
description: "Use when you need to plan or run a SkyPilot multi-cloud or managed-job workload."
---

# Schedule workloads with SkyPilot

## Inputs and scope

Authorized clouds, resource budget, region/data restrictions, task command, and checkpoint destination. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect current credentials/capabilities and choose allowed accelerator fallbacks from actual availability.
2. Define reproducible setup/run phases, synchronized working files, mounts, and secret injection.
3. Configure idle termination or managed recovery with durable checkpoints and bounded retries.
4. Run a small job and inspect recovery, output retrieval, and resource shutdown before scaling.

## Checks and failure handling

- Verify spot recovery resumes the same experiment rather than silently restarting a new one.
- Include storage and transfer costs and confirm no resources remain active after completion.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Task specification, resource selection rationale, recovery test, output manifest, and cleanup status. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
