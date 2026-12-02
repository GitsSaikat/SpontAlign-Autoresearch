---
name: sa-de-extract-consistent-databases
description: "Use when you need to obtain a research extract whose cross-table consistency is justified."
---

# Extract consistent database snapshots

## Inputs and scope

Database, tables, access rights, transaction isolation and snapshot requirements. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define whether the study needs one transaction snapshot or a documented weaker extract.
2. Inspect backend/driver isolation, transaction lifetime and streaming cursor behavior.
3. Choose keyset/chunked extraction without assuming multiple connections share a snapshot.
4. Retain table/query versions, filters and schema alongside raw extracts.
5. Reconcile identities and totals and test concurrent-update scenarios in an isolated fixture.

## Checks and failure handling

- A chunked extract is not automatically transactionally consistent.
- Connection-pool behavior can change transaction boundaries.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A snapshot/extraction record with isolation guarantees and validated scope. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
