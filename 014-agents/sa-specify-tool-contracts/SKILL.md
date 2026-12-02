---
name: sa-specify-tool-contracts
description: "Use when you need to define reliable tool interfaces for research automation."
---

# Specify research tool contracts

## Inputs and scope

Tool operation, inputs/outputs, side effects, resource limits, and failure cases. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define typed arguments and distinguish read-only operations from mutations.
2. Specify success evidence, error types, timeout, retry, and idempotency behavior.
3. Limit path/network/data scope and keep returned content separate from instructions.
4. Test malformed inputs, partial success, and ambiguous completion.

5. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). Specify MCP input and output schemas, application permissions, cancellation cleanup and effect reconciliation. Verify malformed inputs and unauthorized identities using documented in-memory tests before connecting live scientific resources.

## Checks and failure handling

- Do not retry non-idempotent actions without reconciliation.
- Validate actual effects instead of relying on a success-shaped message.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Tool contract, example calls/results, and failure regression cases. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
