---
name: sa-de-choose-execution-strategy
description: "Use when you need to select an execution model using workload semantics and measured resource limits."
---

# Choose local or distributed execution

## Inputs and scope

Data size, transformations, memory, concurrency and existing infrastructure. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Estimate peak live data and intermediate expansion rather than input size alone.
2. Test a representative local lazy/streamed route and identify unsupported operators.
3. Consider Spark or Dask only when partitioning/scaling requirements justify it.
4. Preserve exact schema/null/order semantics across candidate engines.
5. Record the minimal viable strategy and a concrete threshold for revisiting it.

## Checks and failure handling

- Distributed overhead can dominate small workloads.
- Streaming collection does not guarantee every operator uses bounded memory.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An execution decision backed by correctness and resource observations. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
