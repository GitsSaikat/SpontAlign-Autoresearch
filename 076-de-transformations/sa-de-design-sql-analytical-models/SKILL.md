---
name: sa-de-design-sql-analytical-models
description: "Use when you need to build modular analytical tables whose grain lineage and tests preserve the research question."
---

# Design SQL analytical models

## Inputs and scope

Business/scientific definitions, source schemas, warehouse dialect and model consumers. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define staging, intermediate and analytical model responsibilities with explicit grain.
2. Write deterministic transformations and declared dependencies using appropriate dbt or SQL tooling.
3. Specify tests for identity, relationships, accepted values and substantive domain invariants.
4. Inspect compiled SQL and backend semantics before execution.
5. Validate a tiny reference and document assumptions, refresh behavior and model version.

## Checks and failure handling

- A passing SQL parser or dbt compilation does not prove scientific correctness.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A model graph, compiled artifacts, reference comparison and semantic documentation. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
