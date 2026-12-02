---
name: sa-configure-nemo-rails
description: "Use when you need to build or troubleshoot a NeMo Guardrails application policy flow."
---

# Configure NeMo Guardrails

## Inputs and scope

Policy requirements, installed Colang/runtime versions, tools/actions, and representative conversations. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Select the version-matched flow syntax and express each policy as a testable action or transition.
2. Separate input checks, retrieval/tool constraints, and output checks, keeping factual verification distinct from policy classification.
3. Register minimal actions with explicit inputs, timeouts, exception behavior, and output types.
4. Exercise accepted, rejected, ambiguous, and multi-turn conversations before connecting a production workflow.

## Checks and failure handling

- Check that exception paths cannot bypass required constraints or leak hidden action output.
- Measure overblocking and latency; LLM self-checks do not replace evidence-based factual verification.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Rails configuration, action contracts, conversation regression cases, and policy/latency evaluation. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
