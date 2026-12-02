---
name: sa-qml-benchmark-classical-controls
description: "Use when you need to determine whether a QML result survives strong classical and encoding-matched comparisons."
---

# Benchmark classical controls

## Inputs and scope

Task, data/access model, quantum function family, classical candidates, and tuning/resource budget. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Include simple constant/linear controls, an appropriate strong nonlinear baseline, and a classically matched feature/kernel control where derivable.
2. Match data splits, preprocessing information, model-selection opportunities, and reporting units.
3. Account for quantum state preparation, all circuit/shot/mitigation calls, and actual classical training/inference resources.
4. Evaluate independent runs on frozen data and inspect where gains or losses occur.
5. Test whether a small classical representation reproduces the quantum predictions before suggesting a specifically quantum benefit.

## Checks and failure handling

- Do not compare a tuned quantum method to an untuned straw baseline.
- Simulator wall time is classical computation; a predictive gain alone is not a demonstrated computational quantum advantage.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Matched benchmark protocol, complete trial/cost ledger, paired predictions, and scoped comparison. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
