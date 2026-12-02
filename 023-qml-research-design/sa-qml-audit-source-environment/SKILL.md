---
name: sa-qml-audit-source-environment
description: "Use when you need to resolve documentation/version conflicts and prepare a reproducible QML execution environment."
---

# Audit QML sources and environments

## Inputs and scope

Supplied TXT collections, installed packages, target platform, and requested backend features. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Read source collection headers and source locators; distinguish current API guidance from release notes, examples, and retrieval summaries.
2. Inventory installed Python, numerical, PennyLane, Qiskit/Aer, and Mitiq versions without upgrading the shared environment.
3. Check required signatures and backend capabilities against matching official documentation and package metadata.
4. Use separate environments when dependency constraints conflict. Run a minimal reference or backend smoke test and save the resolved versions.
5. Record the selected operation, exact source hash, compatible package and verification date; keep Aer simulation and Qiskit Machine Learning operations distinct.

## Checks and failure handling

- The PennyLane/Aer TXT files are partial unpinned collections; successful retrieval is not complete coverage.
- Inspect Mitiq executor return annotations and frontend conversion support for the actual installed release.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Source/version matrix, environment specification, smoke status, and explicit unresolved compatibility gaps. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
