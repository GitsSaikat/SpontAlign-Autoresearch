---
name: sa-de-specify-data-contracts
description: "Use when you need to define a dataset in terms that preserve scientific meaning across tools and runs."
---

# Specify research data contracts

## Inputs and scope

Research question, observational units, source descriptions and intended consumers. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define population, unit of observation, primary identity, granularity and coverage.
2. Specify field meaning, units, domains, null semantics, time axes and provenance.
3. State uniqueness, cardinality, completeness and allowed evolution with severity levels.
4. Link every contract to the research estimand and consumer assumptions.
5. Create tiny valid/invalid examples and verify contracts before bulk ingestion.

## Checks and failure handling

- A column schema alone does not define a scientific dataset.
- Inferred types cannot replace agreed units or entity identity.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A semantic contract with executable checks and consumer impact rules. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
