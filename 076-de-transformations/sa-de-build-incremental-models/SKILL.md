---
name: sa-de-build-incremental-models
description: "Use when you need to maintain derived tables correctly under new late corrected and deleted source records."
---

# Build incremental analytical models

## Inputs and scope

Model query, merge keys, dependency windows, source changes and target capabilities. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Derive which output rows can change from each kind of source update.
2. Choose safe incremental filters and merge behavior, including time-window dependencies.
3. Handle corrected history and deletes explicitly rather than appending blindly.
4. Compare incremental results with a full recomputation over the same frozen source.
5. Test retries, empty runs and schema changes before publishing the new model version.

## Checks and failure handling

- A unique merge key does not ensure the incremental filter selects all affected rows.
- Backfilled source data can invalidate old aggregates outside the latest partition.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An incremental dependency rule and full-refresh equivalence evidence. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
