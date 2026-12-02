---
name: sa-plan-compute-budgets
description: "Use when you need to estimate and enforce research resource limits."
---

# Plan compute budgets

## Inputs and scope

Study matrix, pilot timings, device/storage needs, prices if relevant, and hard ceilings. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Measure a small representative pilot rather than assuming linear scaling.
2. Estimate run counts, retries, storage, transfer, and reporting overhead.
3. Allocate exploration and final-evaluation budgets separately.
4. Define monitoring and stop thresholds and revise forecasts from observed usage.

5. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). Count provider retries, fallbacks, queueing and failed calls in the full study budget. Test exhaustion and rate-limit behavior with fixtures and record the actual deployment identity for every successful or failed attempt.

## Checks and failure handling

- Verify current prices from official sources for cost decisions.
- Include uncertainty and already-spent resources in remaining-budget estimates.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Budget table, monitoring plan, and explicit stopping thresholds. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
