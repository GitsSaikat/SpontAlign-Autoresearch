---
name: sa-qml-characterize-noise
description: "Use when you need to build and audit noise models relevant to a quantum-learning question."
---

# Characterize QML noise

## Inputs and scope

Circuit gates/timings, backend or synthetic error assumptions, readout mapping, and ideal reference. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Separate gate, decoherence, readout, and sampling effects with explicit channel definitions and units.
2. Validate one-qubit channels on known states and check density-matrix trace/positivity.
3. Attach channels to compiled operations and compare ideal, isolated-error, and combined-error settings.
4. If using device-derived noise, record calibration time and missing effects instead of calling it a complete hardware model.
5. Study sensitivity over a justified noise range and relate errors to the learning target.

## Checks and failure handling

- Noise probabilities or relaxation constants must satisfy physical constraints and consistent time units.
- Avoid inferring algorithm robustness from one convenient depolarizing channel.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Noise/channel manifest, physical-validity tests, coverage limits, and task-level sensitivity results. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
