---
name: sa-qml-build-variational-models
description: "Use when you need to implement a parameterized circuit classifier or regressor with a defensible baseline."
---

# Build variational QML models

## Inputs and scope

Encoding, ansatz/wire contract, observables, learning objective, backend, and independent data splits. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the mathematical prediction function and loss, including output scaling or calibrated probabilities when required.
2. Implement a minimal circuit with explicit gate order, parameters, entanglers, and measurement semantics.
3. Check a few states, outputs, and gradients against independent exact calculations before fitting.
4. Train a small baseline and the circuit with matched model-selection opportunities, saving best-development and final parameter states distinctly.
5. Evaluate once on frozen data and inspect failures and resource use, not just the best score.

## Checks and failure handling

- A bounded expectation is not automatically a calibrated class probability.
- Preserve nonconverged runs and test whether the function family has a simple classical equivalent.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Circuit/model specification, verified loss/gradient path, training records, and held-out baseline comparison. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
