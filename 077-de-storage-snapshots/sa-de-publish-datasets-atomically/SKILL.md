---
name: sa-de-publish-datasets-atomically
description: "Use when you need to avoid exposing partial multi-file outputs or advancing state before publication succeeds."
---

# Publish datasets with explicit commit boundaries

## Inputs and scope

Storage semantics, consumers, output layout, checkpoint state and authorized target. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define what constitutes one visible dataset version and which operations are atomic.
2. Write into an isolated staging/version location without overwriting protected data.
3. Validate all required objects and only then publish a manifest/catalog pointer using supported conditional/transactional semantics.
4. Advance ingestion/model state after a recoverable durable commit boundary.
5. Inject failures before/after each boundary and prove recovery behavior on a tiny fixture.

## Checks and failure handling

- Directory rename and object-store writes do not share universal atomicity guarantees.
- Exactly-once publication requires a complete source-to-sink state argument.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A publication state machine, failure/recovery matrix and actual validation evidence. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
