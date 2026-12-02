---
name: sa-qml-build-hybrid-networks
description: "Use when you need to connect a quantum circuit layer to a classical learning pipeline."
---

# Build hybrid quantum-classical networks

## Inputs and scope

Classical feature network, QNode interface, tensor shapes/dtypes, objective, backend, and training budget. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify which classical features feed which gates and which measured outputs feed the prediction head.
2. Match interface and parameter signatures to the installed PennyLane/PyTorch or JAX path; verify batch semantics explicitly.
3. Inspect gradients separately in the classical encoder, quantum parameters, and classical head, preventing detached conversions.
4. Overfit a tiny sample, then run a bounded train/development cycle with consistent preprocessing and checkpoint identities.
5. Compare a head-only and classical-layer replacement to determine whether the quantum component adds useful behavior.

## Checks and failure handling

- Do not attribute a gain from a large classical encoder to the quantum circuit without ablation.
- Shot-based differentiation and broadcasting require backend-supported methods; do not silently substitute analytic gradients.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Hybrid interface contract, gradient audit, reloadable model, ablations, and resource-aware evaluation. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
