---
name: sa-de-manage-delta-tables
description: "Use when you need to apply supported Delta table operations with explicit version retention and concurrency semantics."
---

# Manage Delta research tables

## Inputs and scope

Table, delta-rs version, storage backend, schema and requested mutations. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the installed protocol/feature support and pin compatible readers/writers.
2. Define append, merge, update and delete semantics for the research identity model.
3. Validate tiny operations and compare content with an independent reference.
4. Record table versions and conflict/retry outcomes without assuming cross-table atomicity.
5. Treat vacuum/retention changes as separate destructive actions requiring explicit authorization and protected-snapshot review.

## Checks and failure handling

- Logical deletion does not mean old data has been physically removed.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A Delta table operation dossier with version and retention boundaries. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
