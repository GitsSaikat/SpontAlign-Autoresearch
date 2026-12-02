---
name: sa-de-manage-schema-evolution
description: "Use when you need to change dataset structure without silently breaking consumers or scientific definitions."
---

# Manage schema evolution

## Inputs and scope

Old/new schemas, producer changes, consumer contracts and table-format capabilities. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Classify additions, removals, renames, widening, nullability and meaning changes.
2. Distinguish technical readability from semantic compatibility for each consumer.
3. Plan adapters or explicit version changes and preserve historical snapshots.
4. Test old/new readers and mixed-version partitions under installed table/engine capabilities.
5. Record rollout, rollback and impact on prior analyses.

## Checks and failure handling

- A permitted table-format change need not be scientifically compatible.
- Renaming a field is not always equivalent to drop-and-add.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A migration/compatibility matrix, test record and versioned rollout plan. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
