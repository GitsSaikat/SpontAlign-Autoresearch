---
name: sa-de-design-incremental-loads
description: "Use when you need to advance source watermarks only when durable target state supports safe replay."
---

# Design incremental ingestion

## Inputs and scope

Source update semantics, target identity, cursor, deletion policy and pipeline state. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define a total cursor order, tie handling, overlap window and stable merge key. For a stable (updated_at, id) order use the lexicographic predicate updated_at > t OR (updated_at = t AND id > k); test late visibility separately.
2. Separate observed high-water marks from committed durable checkpoints. An extraction checkpoint can follow a recoverable immutable raw outbox commit; a sink checkpoint follows final durable publication.
3. Design replay-safe writes and deletion/correction handling for the destination.
4. Exercise tied timestamps, late updates, empty runs and failure between write and checkpoint.
5. Compare a bounded replay with a full reference and record freshness/completeness limits.

## Checks and failure handling

- Advancing the watermark before commit can cause permanent omission.
- Timestamp-only strict greater-than filters can lose equal-timestamp records.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An incremental contract, state-transition plan and replay evidence. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
