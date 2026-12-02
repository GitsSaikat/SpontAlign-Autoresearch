---
name: sa-de-ingest-paginated-apis
description: "Use when you need to extract API records without silent omissions duplication or unbounded retries."
---

# Ingest paginated research APIs

## Inputs and scope

Authorized endpoint, pagination contract, rate limits and target schema. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose cursor, keyset or offset pagination only after verifying source behavior.
2. Persist raw responses and page/cursor metadata with secrets redacted.
3. Detect repeated cursors, unstable ordering, empty intermediate pages and partial failures.
4. Retry only safe operations with bounded backoff and respect source throttling.
5. Reconcile record identities and source totals where meaningful; implement pagination only from a retained definition of its cursor, termination and retry semantics.

## Checks and failure handling

- Offset paging over a changing source can omit records even when every page succeeds.
- Bounded retries need a terminal partial/blocked status.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A resumable extraction with completeness evidence and explicit remaining gaps. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
