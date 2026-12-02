---
name: sa-de-manage-pipeline-state
description: "Use when you need to make persistent workflow state auditable recoverable and consistent with durable outputs."
---

# Manage checkpoints and pipeline state

## Inputs and scope

Watermarks, offsets, cache/materialization records and source/sink commit semantics. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inventory state ownership and distinguish advisory caches from correctness-critical checkpoints.
2. Define allowed state transitions and atomic/recoverable relationships to output commits.
3. Version state schema and redact secrets from logs.
4. Test crash, stale worker, concurrent update and state-loss scenarios.
5. Restore from durable receipts or replayable raw data and record any unrecoverable interval.

## Checks and failure handling

- A source cursor stored successfully does not prove the corresponding data was committed.
- Cache invalidation can affect correctness when stale listings are treated as complete.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A state contract, transition/recovery evidence and failure boundary. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
