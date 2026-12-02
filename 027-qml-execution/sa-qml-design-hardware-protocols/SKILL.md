---
name: sa-qml-design-hardware-protocols
description: "Use when you need to prepare a processor-agnostic hardware experiment protocol using documented circuit and noise models."
---

# Design quantum hardware protocols

## Inputs and scope

Validated simulation, target backend or provider, observable/circuit set, account access, and authorized cost ceiling. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the circuit, observables, shot allocation and scientific comparison.
2. Use recorded calibration values to construct the documented simulator noise model.
3. Run supported simulator controls and freeze the circuit, seeds and measurement definitions.
4. Prepare an execution manifest containing circuit hashes, shot budgets and expected output schema.
5. Define acceptance checks comparing raw counts, observable estimates and calibration conditions for the planned experiment.

## Checks and failure handling

- Keep finite-shot uncertainty attached to observable estimates.
- Preserve authorized compute budgets and frozen study inputs.

## Deliverable

A hardware-study protocol, simulator controls and execution-ready manifest. Record the executed evidence and next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
