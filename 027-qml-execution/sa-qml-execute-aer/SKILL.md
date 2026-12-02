---
name: sa-qml-execute-aer
description: "Use when you need to simulate QML circuits with Qiskit Aer and inspect exact/noisy/shot execution."
---

# Execute Qiskit Aer studies

## Inputs and scope

Qiskit/Aer versions, circuit/parameters, observables, simulation method, noise, and sampling budget. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect supported Aer methods and choose statevector, density matrix, stabilizer, or MPS only when its assumptions fit.
2. Transpile with explicit basis/connectivity/seed settings and retain original/transpiled circuits and parameter maps.
3. Verify asymmetric state probabilities and observable ordering against independent small-system results.
4. Execute saved-state or expectation paths separately from finite-shot counts; parse actual result metadata rather than assuming a primitive interface.
5. Profile realistic batches and record method precision, noise, truncation settings, and memory limits.

## Checks and failure handling

- Stabilizer methods do not support arbitrary non-Clifford variational circuits; MPS accuracy/cost depends on entanglement and truncation.
- Noise must attach to gates actually present after transpilation; Aer is not the separate Qiskit Machine Learning package.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Aer/transpilation configuration, circuit/result manifest, correctness checks, and measured resource limits. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
