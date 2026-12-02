---
name: sa-qml-compile-profile-circuits
description: "Use when you need to assess how decomposition, transpilation, batching, and approximation affect QML correctness and cost."
---

# Compile and profile QML circuits

## Inputs and scope

Logical circuits, backend gate set/connectivity, compilation options, and representative workloads. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Save an uncompiled logical reference and define the outputs/gradients that must be preserved.
2. Apply one transform at a time and inspect gate counts, two-qubit depth, wire mapping, and parameter identities.
3. Compare ideal outputs before attributing any noisy performance change to an algorithmic improvement.
4. Measure compile, execution, data transfer, and repeated-evaluation costs separately, including cache behavior.
5. Tune performance on development circuits and freeze choices before final evaluation.

## Checks and failure handling

- Do not let a compiler optimize away noise-scaling gates in mitigation experiments.
- A shallower logical circuit is not necessarily faster after hardware mapping or measurement expansion.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Transform/transpile recipe, equivalence checks, logical/physical resources, and timing profile. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
