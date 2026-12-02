---
name: sa-de-manage-iceberg-tables
description: "Use when you need to use supported Iceberg catalog and snapshot operations without assuming cross-engine compatibility."
---

# Manage Iceberg research tables

## Inputs and scope

Catalog, table schema, engine versions, storage and authorized operation scope. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect installed PyIceberg/catalog capabilities and table format version.
2. Define keys, partition transforms, schema evolution and commit expectations.
3. Validate a tiny write/read/snapshot cycle and retain actual catalog/storage metadata.
4. Exercise concurrent-update and reader compatibility assumptions in isolation.
5. Preserve snapshot lineage and record the catalog and snapshot operations selected for execution.

## Checks and failure handling

- Catalog commits and storage object operations have different consistency boundaries.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An Iceberg operation record, compatibility matrix and versioned dataset state. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
