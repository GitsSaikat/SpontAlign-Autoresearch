---
name: sa-ss-harmonize-social-data
description: "Use when you need to assemble comparable social indicators and population data."
---

# Harmonize official and comparative social data

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Discover relevant indicators, surveys, variables and geographic codes through documented metadata operations.
2. Record definitions, units, reference periods, survey universes and release revisions before joining data.
3. Build explicit crosswalks for territories, classifications and changes in administrative boundaries.
4. Test joins, denominators and temporal alignment; preserve source values and separate derived conversions.
5. Freeze an analysis snapshot with provenance and document which comparisons share a common meaning.

## Checks and failure handling

- Use the documented WDI search and metadata subset; fetch observations through a separately verified supported retrieval interface when needed.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A harmonized dataset specification, source crosswalk and comparable-cohort evidence. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
