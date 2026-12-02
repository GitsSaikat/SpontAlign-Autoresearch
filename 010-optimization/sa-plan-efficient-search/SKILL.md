---
name: sa-plan-efficient-search
description: "Use when you need to design a bounded search over research configurations."
---

# Plan efficient parameter searches

## Inputs and scope

Parameters, valid ranges/dependencies, objective, development data, trial costs, and final-test policy. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose a simple search strategy matched to the budget and parameter types.
2. Freeze the objective, resource accounting, and invalid-trial handling.
3. Record all proposals/results and use early stopping only with a defensible intermediate signal.
4. Select on development evidence and perform independent final evaluation.

5. For a costly bounded search, compare documented feasible Bayesian proposals with a simple baseline; log every candidate and cost, then confirm the selected result independently.

## Checks and failure handling

- Count tuning cost and failed trials.
- Do not repeatedly inspect the final test set or compare unequal budgets without disclosure.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Search protocol, complete trial ledger, selected configuration, and independent evaluation plan. Record the checks executed and their evidence.

## Resources

- [Updated ML/GPU operation sources](references/source-excerpts.json)
- [Source-use record](references/source-use.json)

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
