---
name: sa-de-coordinate-transactions-and-concurrency
description: "Use when you need to prevent races lost updates and inconsistent publication across pipeline workers."
---

# Coordinate transactions and concurrent writers

## Inputs and scope

Writer/reader processes, database/catalog isolation, ownership and shared resources. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the conflict model and invariants at each storage boundary.
2. Use supported transactions, conditional commits or scoped locks with explicit lease/fencing behavior where needed.
3. Bound retries and ensure retry logic re-reads current state appropriately.
4. Test duplicate workers, write skew, lost acknowledgment and concurrent schema changes on an isolated fixture.
5. Document guarantees that do not extend across systems or tables.

## Checks and failure handling

- An in-process lock does not coordinate separate hosts.
- A transaction on one database cannot atomically commit an unrelated external service by default.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A concurrency/commit contract and adversarial interleaving evidence. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
