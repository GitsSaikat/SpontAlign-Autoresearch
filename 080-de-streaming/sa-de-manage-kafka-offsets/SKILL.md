---
name: sa-de-manage-kafka-offsets
description: "Use when you need to consume events with a source-to-sink checkpoint policy that supports safe replay."
---

# Manage Kafka offsets and rebalances

## Inputs and scope

Consumer group, assignment strategy, sink behavior and commit requirements. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define auto/manual offset behavior and the point at which effects become durable.
2. Inspect callback, poll, delivery and rebalance APIs for the pinned client version.
3. Handle partition revocation and in-flight work without committing unprocessed messages.
4. Test crash after sink write, before offset commit and during rebalance.
5. Record observed replay/duplication/loss behavior and any transactional scope.

## Checks and failure handling

- Committing offsets early can lose effects; committing late can replay them.
- Producer idempotence does not make arbitrary external sink effects exactly once.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An offset/commit contract and bounded failure/rebalance evidence. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
