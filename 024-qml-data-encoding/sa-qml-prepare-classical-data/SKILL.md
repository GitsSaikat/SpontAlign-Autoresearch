---
name: sa-qml-prepare-classical-data
description: "Use when you need to prepare leakage-safe classical data for a quantum/classical learning comparison."
---

# Prepare classical data for QML

## Inputs and scope

Task, raw features/labels or permission to generate fixtures, source groups, and feature/qubit budget. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Assign stable source IDs and split independent units before fitting any preprocessing or selecting features.
2. Fit imputation, scaling, dimensionality reduction, and feature selection on training data only.
3. Specify angle ranges, periodicity, missing values, and out-of-distribution behavior for the intended encoding.
4. Keep the same original data access and preprocessing budget for classical baselines; preserve raw and transformed arrays separately.
5. Inspect class balance, feature correlations, duplicates, group/time leakage, and small exact encoding examples.

## Checks and failure handling

- Do not normalize each evaluation example using information unavailable at deployment.
- Dimensionality reduction and state preparation costs belong in the resource ledger; amplitudes are not free quantum memory access.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Dataset/split/preprocessing manifest, transformed samples, and input contract shared by quantum and classical models. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
