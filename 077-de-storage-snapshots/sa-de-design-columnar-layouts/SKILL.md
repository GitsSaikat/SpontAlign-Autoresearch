---
name: sa-de-design-columnar-layouts
description: "Use when you need to choose file partition and row-group structure using measured workload requirements."
---

# Design columnar dataset layouts

## Inputs and scope

Query patterns, schemas, data size, storage backend and consumer engines. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define access patterns and correctness requirements before partitioning.
2. Choose Parquet/Arrow encodings, compression and target file/row-group sizes with declared tradeoffs.
3. Balance pruning against high-cardinality directories and small-file overhead.
4. Verify schema metadata and round-trip type/null preservation.
5. Benchmark representative cold/warm scans after output equivalence checks.

## Checks and failure handling

- A partition layout optimized for one filter can harm other workloads.
- Compression ratio alone is not an end-to-end performance result.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A layout decision, compatibility checks and scoped workload evidence. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
