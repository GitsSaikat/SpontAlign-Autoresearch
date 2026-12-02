---
name: sa-de-harmonize-units-and-categories
description: "Use when you need to combine sources without confusing numerically compatible but semantically different measurements."
---

# Harmonize units and category meanings

## Inputs and scope

Dictionaries, unit conventions, codebooks, category versions and source mappings. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define physical/statistical units, scale, aggregation interval and measurement method.
2. Create versioned conversion and category mappings with unknown/unmapped states.
3. Separate measured zero, censored values and structural missingness.
4. Check conservation/dimensional relationships and known reference cases.
5. Assess whether harmonization changes comparability or requires a source-specific analysis.

## Checks and failure handling

- Equal column names do not establish equal meaning.
- Unit conversions can depend on context or calibration, not only a scale factor.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A harmonization map, conversion checks and comparability limits. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
