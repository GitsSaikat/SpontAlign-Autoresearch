---
name: sa-optimize-dspy
description: "Use when you need to define or optimize DSPy programs under a task-specific evaluation."
---

# Optimize task programs with DSPy

## Inputs and scope

Input/output signature, provider/model, training/development/test examples, metric, and search budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define typed signatures and a minimal unoptimized program with inspectable outputs.
2. Validate the metric on good, bad, empty, and malformed predictions before optimizing prompts or demonstrations.
3. Optimize only on the allowed search partitions, logging trials, seeds, model calls, and costs.
4. Freeze the selected program and evaluate once on untouched examples against the original program.

## Checks and failure handling

- Check metric shortcuts, answer leakage, and judge bias.
- Separate prompt/program search cost from inference cost and do not claim generalization from the optimizer's development score.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Program/signature, metric tests, optimization log, frozen artifact, and held-out comparison. Record the checks executed and their evidence.

## Resources

- [references/examples.md](references/examples.md)
- [references/modules.md](references/modules.md)
- [references/optimizers.md](references/optimizers.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
