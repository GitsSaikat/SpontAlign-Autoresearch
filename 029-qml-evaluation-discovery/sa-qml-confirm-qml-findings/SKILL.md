---
name: sa-qml-confirm-qml-findings
description: "Use when you need to validate exploratory QML findings on fresh conditions with uncertainty and failure reporting."
---

# Confirm QML findings

## Inputs and scope

Frozen selected method, exploratory evidence, prespecified claim, fresh data/instances/seeds, and budget. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze the method and claim before drawing new confirmatory units or inspecting their outcomes.
2. Choose independent units appropriate to the claim and keep data, initialization, shots, and hardware repeats distinguished.
3. Define paired comparisons, uncertainty, multiplicity, missing-run handling, and stopping rules.
4. Execute without tuning on confirmatory outcomes and report all runs and protocol deviations.
5. Mark a result supported, contradicted, or inconclusive at the tested scope, preserving failed gates and negative evidence.

## Checks and failure handling

- Fresh initialization alone does not establish generalization to new task distributions.
- A non-significant difference is not equivalence; define an equivalence/noninferiority margin prospectively when needed.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Confirmation protocol, unit manifest, complete results, uncertainty, and immutable claim-status decision. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
