---
name: sa-de-control-memory-and-spill
description: "Use when you need to derive and test a resource plan for large data transformations."
---

# Control memory and spill behavior

## Inputs and scope

Pipeline, data expansion factors, worker limits and storage bandwidth. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Estimate intermediate/live memory for joins, grouping, parsing and caching.
2. Identify which operations can stream and which require global state.
3. Configure supported chunking, spill and concurrency limits after inspecting installed APIs.
4. Test adverse cardinality and skew under bounded resource caps.
5. Report OOM, spilling and censored runs alongside successful measurements.

## Checks and failure handling

- Chunked reading alone does not make downstream global operations bounded-memory.
- Collecting distributed results locally can defeat the resource plan.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A memory/spill budget, measured limits and safe execution envelope. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
