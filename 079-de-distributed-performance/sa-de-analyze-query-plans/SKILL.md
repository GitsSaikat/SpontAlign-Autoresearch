---
name: sa-de-analyze-query-plans
description: "Use when you need to identify expensive data operations without changing their scientific semantics."
---

# Analyze query plans and pushdown

## Inputs and scope

Query/transformation, input layout, engine version and correctness reference. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Capture logical/physical plans and actual input/output cardinalities.
2. Inspect filter/projection pushdown, join strategy, scans, materialization and UDF barriers.
3. Form a concrete bottleneck hypothesis and change one justified plan/layout factor.
4. Compare equivalent outputs before measuring performance.
5. Record actual runtime/resource evidence and unsupported optimizer assumptions.

## Checks and failure handling

- An appealing plan is not a measured speedup.
- Reordering floating-point reductions can change numerical outputs and needs a tolerance contract.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A plan diagnosis, tested intervention and scoped performance result. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
