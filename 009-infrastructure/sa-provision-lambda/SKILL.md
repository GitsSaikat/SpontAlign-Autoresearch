---
name: sa-provision-lambda
description: "Use when you need to plan and manage an authorized Lambda GPU workload."
---

# Provision Lambda compute

## Inputs and scope

Approved cost/time ceiling, region, device requirements, persistent storage, and workload image. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect current account capacity and pricing through an available official interface; produce a concrete resource plan.
2. Separate persistent data from instance-local scratch and verify region/storage attachment compatibility.
3. Launch only within the authorized resource scope, record instance IDs, and run import/GPU/storage checks.
4. Run the bounded job with checkpoints and verify outputs are durable before terminating resources.

## Checks and failure handling

- Check idle time, storage charges, and termination state explicitly.
- Keep credentials out of commands, logs, and artifacts; do not treat old example prices or availability as current.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Resource/cost plan, instance and environment record, durable output manifest, and shutdown status. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
