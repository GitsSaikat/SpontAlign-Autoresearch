---
name: sa-de-make-tasks-replay-safe
description: "Use when you need to ensure retries and repeated runs do not duplicate lose or silently change research records."
---

# Make data tasks replay-safe

## Inputs and scope

Task side effects, identity keys, transaction support and retry scenarios. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the intended effect of running the same logical task more than once.
2. Use deterministic versioned outputs, idempotent upserts or supported deduplication keys.
3. Separate external side effects from retryable computation and retain commit receipts.
4. Inject failure after write but before acknowledgment/checkpoint.
5. Compare one execution with repeated/recovered executions under the same frozen input.

## Checks and failure handling

- Retry policies cannot make non-idempotent writes safe by themselves.
- Independent side effects may need a transactional outbox or compensating design.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A replay-safety specification and repeated-run/failure evidence. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Transactional replay reference](scripts/transactional_replay_reference.py): run `python scripts/transactional_replay_reference.py` from this skill folder. It checks rollback before commit and replay after lost acknowledgment using an isolated in-memory SQLite fixture. Its ordered synthetic log has explicit versions and rejects gaps/conflicts. This is a one-database reference, not a Kafka, object-store, or real-source guarantee.
