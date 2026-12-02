---
name: sa-evaluate-research-agents
description: "Use when you need to assess agents on complete research tasks rather than activity counts."
---

# Evaluate research agents

## Inputs and scope

Task set, allowed tools, evidence sources, outcome rubric, and cost/time budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define correctness, evidence fidelity, reproducibility, and task-specific success criteria.
2. Freeze tasks and hidden answers/evaluation rules independently of agent development.
3. Run bounded trials retaining tool traces, artifacts, costs, and failures.
4. Compare against simple baselines and review a sample of automatic judgments.

5. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). Compose a frozen Inspect dataset, solver and explicit scorers; establish sandbox and tool-effect permissions before execution. Bound tokens, time and attempts, audit unscorable samples, and distinguish task success from judge agreement.

## Checks and failure handling

- Protect evaluators and ground truth from agent edits.
- Report unsupported claims and incomplete tasks alongside successful outputs.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Evaluation suite, run artifacts, rubric agreement checks, and outcome/cost results. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
