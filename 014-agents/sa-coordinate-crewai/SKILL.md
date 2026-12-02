---
name: sa-coordinate-crewai
description: "Use when you need to implement or troubleshoot a CrewAI task workflow."
---

# Coordinate tasks with CrewAI

## Inputs and scope

Task decomposition, agent/tool capabilities, typed deliverables, execution budget, and review criteria. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Use multiple roles only when their responsibilities and outputs are meaningfully distinct.
2. Define task dependencies and structured handoffs with source/evidence references.
3. Restrict each tool to its required scope and bound retries, delegation depth, and token/time use.
4. Run a small end-to-end task with a failed tool and ambiguous handoff, then evaluate final deliverables against the task rubric.

## Checks and failure handling

- Check provenance survives handoffs and reviewers inspect source evidence rather than simply endorsing previous text.
- Compare with a single-agent baseline when claiming benefits from collaboration.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Crew/task configuration, handoff contracts, failure traces, and outcome/cost assessment. Record the checks executed and their evidence.

## Resources

- [references/flows.md](references/flows.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/tools.md](references/tools.md)
- [references/troubleshooting.md](references/troubleshooting.md)
