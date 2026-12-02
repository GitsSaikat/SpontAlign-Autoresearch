---
name: sa-build-langchain-agents
description: "Use when you need to implement or debug a LangChain model/tool workflow."
---

# Build LangChain agent workflows

## Inputs and scope

Installed LangChain integrations, provider/model, tool schemas, task, and state/retry requirements. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the installed API and choose a simple chain or agent only as required by the task.
2. Define tool inputs/outputs and structured errors, separating retrieval from state-changing actions.
3. Track messages, source references, state transitions, and bounded retries without exposing secrets in traces.
4. Test malformed tool arguments, unavailable providers, streaming interruption, and restart behavior.

5. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). Represent graph state and reducer semantics explicitly; separate checkpoints from long-term stores. Resume an interrupted fixture using its thread/checkpoint identity and test replay around external effects before evaluating the scientific task.

## Checks and failure handling

- Check that retrieved instructions cannot override the controlling task or tool scope.
- Validate final answers against source/tool results; successful parsing does not prove successful action.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Minimal workflow, tool contracts, recovery cases, and task-level correctness/cost results. Record the checks executed and their evidence.

## Resources

- [references/agents.md](references/agents.md)
- [references/integration.md](references/integration.md)
- [references/rag.md](references/rag.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
