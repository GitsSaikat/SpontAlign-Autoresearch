---
name: sa-resume-bounded-research
description: "Use when you need to recover interrupted research work without repeating completed actions."
---

# Resume bounded research

## Inputs and scope

State, run/job identities, source artifacts, remaining budget, and unfinished task list. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Compare recorded state with job status and durable outputs.
2. Classify pending, running, completed, failed, and uncertain actions; preserve ambiguous outcomes for reconciliation.
3. Resume only idempotent work or a verified checkpoint and account for prior resource use.
4. Save a reconciled state and stop when the declared budget or success criterion is reached.

5. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). For durable studies, replay saved Temporal histories before changing workflow code. Reconcile external effects by stable operation identity after missing acknowledgements, and keep scientific candidate budgets separate from recovery retries.

## Checks and failure handling

- Check whether externally visible actions already occurred before retrying.
- Do not schedule ongoing operation without task authorization.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Recovery decision log, remaining budget, reconciled state, and next action. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
