---
name: sa-qml-optimize-quantum-geometry
description: "Use when you need to evaluate quantum natural-gradient or metric-aware optimization."
---

# Optimize with quantum geometry

## Inputs and scope

Parameterized pure/mixed model, metric definition, loss, supported differentiation, and measurement budget. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the metric and its assumptions; distinguish Fubini-Study, Fisher-related, and approximated/block-diagonal constructions.
2. Compute a small metric and inspect symmetry, eigenvalues, rank deficiency, and parameter redundancies.
3. Select damping, pseudoinverse, or approximation using development evidence and count metric-estimation circuits.
4. Compare against a simple optimizer at matched wall time or circuit/shot budget.
5. Inspect stability and sensitivity to regularization, finite shots, and noise before scaling.

## Checks and failure handling

- Do not silently invert a singular metric or hide approximation choices.
- Faster progress per optimizer step is insufficient when metric construction dominates cost.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Metric/regularization specification, numerical checks, complete cost accounting, and matched optimizer comparison. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
