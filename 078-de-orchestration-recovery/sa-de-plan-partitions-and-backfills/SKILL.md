---
name: sa-de-plan-partitions-and-backfills
description: "Use when you need to recompute affected data without corrupting current outputs or leaking future information."
---

# Plan partitions and backfills

## Inputs and scope

Partition definitions, dependency windows, source corrections and protected runs. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define logical partition time independently of execution wall clock.
2. Derive upstream/downstream affected partitions from transformation semantics.
3. Freeze source snapshots appropriate to each research availability rule.
4. Backfill into isolated versioned outputs with concurrency and retry limits.
5. Reconcile against a full reference and promote only complete validated partitions.

## Checks and failure handling

- Backfilling with present-day corrected data changes a historical as-known dataset.
- A partition-local change can affect overlapping windows elsewhere.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A bounded backfill plan, affected-partition map and reconciliation report. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
