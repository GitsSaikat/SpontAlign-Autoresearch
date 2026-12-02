---
name: sa-qml-generate-quantum-data
description: "Use when you need to construct reproducible quantum-state, circuit, or process datasets with independently checkable labels."
---

# Generate quantum data and labels

## Inputs and scope

Physical or synthetic task, state/circuit distribution, system size, observables, and label mechanism. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define pure/mixed states, preparation circuits, parameter distributions, and independent sample identity.
2. Generate training/development/test families with separate parameter draws or declared structural generalization splits.
3. Obtain small-system reference labels from exact state/density calculations or an explicitly named independent method.
4. Preserve states or preparation circuits, measurement settings, seeds, units, and label uncertainty.
5. Inspect state normalization, density-matrix positivity/trace, duplicate symmetries, and whether labels leak through metadata.

## Checks and failure handling

- Distinguish access to a classical state description from physical copies and measurement-only access.
- Generated labels inherit the generator assumptions; do not present synthetic states as hardware observations.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Quantum dataset generator, preparation/label manifest, split ledger, and physical-validity checks. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
