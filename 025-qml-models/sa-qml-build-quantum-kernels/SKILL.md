---
name: sa-qml-build-quantum-kernels
description: "Use when you need to construct fidelity or projected quantum kernels and evaluate kernel learning."
---

# Build and audit quantum kernels

## Inputs and scope

Feature map, kernel definition, independent data splits, backend/shot policy, and kernel-learning objective. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Write the exact kernel and distinguish pure-state overlap, mixed-state similarity, and measured projected features.
2. Construct training and cross-kernel matrices with stable sample ordering and no test-label access.
3. Check symmetry, diagonals, numerical positive semidefiniteness, and finite-shot uncertainty on a small subset.
4. Tune regularization and any justified matrix repair on development data only; record both raw and repaired kernels.
5. Compare linear, RBF, and encoding-matched classical kernels, counting every pairwise circuit and shot.

## Checks and failure handling

- A PSD repair changes the estimator and must not be hidden.
- Preserve train/test matrix conventions; kernel alignment selected using final labels leaks information.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Kernel implementation, matrix audits, tuning ledger, and matched quality/resource comparison. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
