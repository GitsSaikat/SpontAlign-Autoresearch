---
name: sa-de-specify-event-streams
description: "Use when you need to define event identity ordering and update semantics before implementing streaming research pipelines."
---

# Specify event-stream contracts

## Inputs and scope

Producer events, topic/partition design, keys, schemas and downstream estimand. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define immutable event identity, entity identity and correction/retraction rules.
2. Separate event, ingestion, broker and processing time.
3. State per-key ordering and cross-partition uncertainty.
4. Specify serialization, schema compatibility and poison-event handling.
5. Construct repeated, delayed, out-of-order and key-change examples before selecting operators.

## Checks and failure handling

- Partition ordering is not a universal total event order.
- A broker offset identifies a log position, not necessarily a unique scientific event.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An event contract and edge-case fixture. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
