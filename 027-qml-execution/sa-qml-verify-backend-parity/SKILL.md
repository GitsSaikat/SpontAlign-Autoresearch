---
name: sa-qml-verify-backend-parity
description: "Use when you need to compare circuit behavior across PennyLane, Aer, or an independent reference implementation."
---

# Verify quantum backend parity

## Inputs and scope

Logically equivalent circuits, parameter maps, wire/bit conventions, observables, and numerical tolerances. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define equivalent logical gate sequences and measurement conventions before backend conversion.
2. Test asymmetric product states, entangled states, phase-sensitive observables, and nonzero parameters.
3. Compare probabilities/expectations; compare states only after accounting for ordering and irrelevant global phase.
4. Compare gradients with matched parameter definitions, then finite-shot distributions statistically.
5. Recheck parity after compilation, conversion, quantization/precision, or noise changes.

## Checks and failure handling

- Matching Bell-state counts alone cannot detect many bit-order or phase mistakes.
- Noise-channel parameterizations can differ; match physical channels rather than parameter labels.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Parity cases, parameter/wire mapping, numerical/statistical discrepancies, and supported equivalence scope. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
