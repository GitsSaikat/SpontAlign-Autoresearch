---
name: sa-de-design-stateful-streaming
description: "Use when you need to maintain bounded correct per-key state under event replay and expiration."
---

# Design stateful streaming computations

## Inputs and scope

Stateful operation, key/time semantics, runner/backend and retention limits. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define state contents, update functions, timers and replay behavior.
2. Choose cleanup policies that preserve the intended statistic within explicit lateness assumptions.
3. Estimate state growth under high cardinality, hot keys and idle partitions.
4. Test restart, checkpoint recovery, duplicated events and expiration boundaries.
5. Record backend/runner support and classify unsupported semantics as blocked.

## Checks and failure handling

- Finite state TTL can change completeness or deduplication guarantees.
- Local runner success does not establish production runner behavior.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A state/timer contract, growth budget and restart evidence. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
