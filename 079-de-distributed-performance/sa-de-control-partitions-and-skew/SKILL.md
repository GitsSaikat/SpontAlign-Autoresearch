---
name: sa-de-control-partitions-and-skew
description: "Use when you need to diagnose uneven work and expensive shuffles with an explicit equivalence check."
---

# Control partitions joins and skew

## Inputs and scope

Workload graph, key distributions, partition sizes and resource metrics. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Measure partition/key distributions including heavy hitters and null groups.
2. Identify shuffle, broadcast, spill and straggler mechanisms.
3. Choose repartitioning, preaggregation, salting or join changes only with a semantics-preserving construction.
4. Test the transformation on skewed tiny cases and compare complete outputs.
5. Benchmark representative independent workloads with all failed runs retained.

## Checks and failure handling

- Salting can duplicate or omit aggregates unless the recombination is justified.
- Average partition size conceals tail memory and latency.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A skew mechanism, corrected plan and correctness/performance evidence. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
