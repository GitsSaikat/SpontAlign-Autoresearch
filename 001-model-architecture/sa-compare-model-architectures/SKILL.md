---
name: sa-compare-model-architectures
description: "Use when you need to design a fair architecture comparison."
---

# Compare model architectures

## Inputs and scope

Task, candidate models, data, optimization resources, and comparison objective. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare whether parameters, compute, tokens, latency, or another resource is matched.
2. Establish shared preprocessing and evaluation with architecture-specific requirements documented.
3. Allocate comparable tuning budgets and retain all attempted configurations.
4. Compare independent runs and quality/resource tradeoffs with uncertainty.

## Checks and failure handling

- Do not claim every resource is simultaneously matched when it is not.
- Identify confounding training or preprocessing differences.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Comparison protocol, tuning ledger, and scoped architecture tradeoff report. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
