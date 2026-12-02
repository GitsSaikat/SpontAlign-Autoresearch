---
name: sa-evolve-agent-policies
description: "Use when you need to run bounded agent-workspace evolution with A-Evolve."
---

# Evolve agent policies with A-Evolve

## Inputs and scope

Agent workspace, task/evaluator contracts, training/selection/test partitions, and search budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze the original agent and independently test the evaluator before any evolution.
2. Isolate candidate edits and restrict allowed files/tools; version candidate policies and evaluation data.
3. Execute bounded mutation/selection rounds with recorded proposals, costs, failures, and selection criteria.
4. Evaluate the selected candidate once on untouched tasks and compare against the unchanged agent.

## Checks and failure handling

- Check that candidates cannot edit evaluation labels, reward logic, or resource limits.
- Count all search cost and selection trials; improvement on the evolution set is not prospective generalization.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Evolution configuration, candidate lineage, search-cost log, and held-out agent comparison. Record the checks executed and their evidence.

## Resources

- [references/README.md](references/README.md)
- [references/api.md](references/api.md)
- [references/architecture.md](references/architecture.md)
- [references/design-patterns.md](references/design-patterns.md)
- [references/examples.md](references/examples.md)
- [references/issues.md](references/issues.md)
- [references/releases.md](references/releases.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/tutorials.md](references/tutorials.md)
