---
name: sa-qml-learn-quantum-systems
description: "Use when you need to design learning tasks involving quantum-state properties, phases, dynamics, or processes."
---

# Learn quantum states and processes

## Inputs and scope

Physical system, preparation/access model, observable or process target, train/test distribution, and reference solver. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the scientific target and distinguish state classification, observable prediction, reconstruction, and process learning.
2. Specify physical-copy/measurement access versus full classical descriptions and enforce that access consistently across methods.
3. Generate or ingest valid quantum data with independently verified small-system labels.
4. Fit models under matched copy, measurement, and training budgets; test held-out parameters and structural shifts separately.
5. Inspect physical consistency and identify which conclusions depend on the synthetic system or exact-solver regime.

## Checks and failure handling

- Do not infer full state tomography from a few successful observable predictions.
- Record system-size scaling and exponential classical state-storage costs explicitly.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Task/access specification, quantum-data provenance, reference checks, and scoped generalization results. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
