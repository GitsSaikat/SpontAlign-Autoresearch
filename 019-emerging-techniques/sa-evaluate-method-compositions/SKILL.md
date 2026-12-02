---
name: sa-evaluate-method-compositions
description: "Use when you need to test interactions between combined research techniques."
---

# Evaluate method compositions

## Inputs and scope

Component methods, compatibility assumptions, baseline, outcomes, and resource budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define expected interaction and possible incompatibilities before composing methods.
2. Compare baseline, each component, and the combination where feasible.
3. Match evaluation and account for additional compute/parameters/data.
4. Inspect whether effects are additive, antagonistic, or condition-dependent.

## Checks and failure handling

- Do not attribute a combination gain to an untested mechanism.
- Report unsuccessful combinations and implementation compromises.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Composition protocol, component ablations, and interaction/tradeoff report. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
