---
name: sa-qml-diagnose-trainability
description: "Use when you need to investigate vanishing gradients, barren-plateau hypotheses, and optimization failure."
---

# Diagnose quantum trainability

## Inputs and scope

Circuit family, size/depth range, initialization distribution, cost locality, data, and shot/noise budgets. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Confirm gradients and loss scaling on small known cases before a trainability sweep.
2. Measure gradient distributions across independent initializations and declared sizes/depths, separating exact, shot, and noise effects.
3. Compare local/global costs, entangling patterns, initialization, and layerwise training using controlled changes.
4. Estimate uncertainty at the initialization/problem-instance level and preserve nonconvergent cases.
5. State whether evidence supports a finite-regime gradient decay pattern, an optimizer issue, or a theoretically established barren plateau.

## Checks and failure handling

- A few tiny gradients or a failed optimizer do not establish exponential barren-plateau scaling.
- Avoid shot-noise floors and numerical precision limits masquerading as genuine gradient decay.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Trainability matrix, verified gradients, scaling diagnostics, controls, and a carefully scoped mechanism assessment. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
