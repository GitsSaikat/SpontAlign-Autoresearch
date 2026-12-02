---
name: sa-de-reconcile-source-changes
description: "Use when you need to keep research datasets consistent with source updates while preserving historical reproducibility."
---

# Reconcile source corrections and deletions

## Inputs and scope

Source change semantics, target history, primary keys and retention requirements. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Distinguish inserts, corrections, hard deletes, tombstones and missing observations.
2. Define event ordering, conflict resolution and effective/observed time.
3. Apply changes through idempotent merges with a preserved raw change log.
4. Test out-of-order corrections, repeated deletes and key reuse.
5. Reconcile full-reference and incremental states and issue a new version without overwriting protected snapshots.

## Checks and failure handling

- Absence from an incomplete extract is not evidence of deletion.
- Correcting historical data can change earlier research conclusions and needs impact review.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A change-reconciliation policy, versioned outputs and downstream impact record. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
