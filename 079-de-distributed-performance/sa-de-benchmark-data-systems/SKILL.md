---
name: sa-de-benchmark-data-systems
description: "Use when you need to compare data engines or pipeline designs under controlled reproducible conditions."
---

# Benchmark equivalent data systems

## Inputs and scope

Candidate implementations, fixed workloads, output reference and research claim. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze result semantics, source snapshots, workload families and tuning budget.
2. Define cold/warm cache, compilation/startup, concurrency and end-to-end measurement boundaries.
3. Validate equivalent outputs before timing and use independent workload instances.
4. Measure latency distributions, throughput, peak resources and cost under the declared load.
5. Retain failures/timeouts and confirm selected improvements on fresh workloads.

## Checks and failure handling

- A single cached query cannot establish general engine superiority.
- Excluding failed runs can reverse a performance comparison.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A benchmark protocol, raw run ledger and workload-scoped claim. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
