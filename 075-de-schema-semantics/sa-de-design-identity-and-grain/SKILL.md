---
name: sa-de-design-identity-and-grain
description: "Use when you need to prevent scientific distortion from ambiguous keys or mixed observational units."
---

# Design entity identity and record grain

## Inputs and scope

Entity definitions, source identifiers, tables and intended analyses. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define one row meaning and distinguish entity, event, measurement and version identifiers.
2. Test key uniqueness and determine whether composite or surrogate identifiers are needed.
3. Model key changes, reuse, duplicates and cross-source linkage uncertainty.
4. Express relationships and expected join cardinalities before combining tables.
5. Challenge the design with repeated visits, multiple sensors and revised records.

## Checks and failure handling

- Dropping duplicate rows without a semantic rule can discard valid repeated measurements.
- A unique surrogate key does not prove unique observational units.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An identity/grain contract and validated relationship map. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
