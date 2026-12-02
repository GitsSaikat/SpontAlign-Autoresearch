---
name: sa-ss-audit-social-data-provenance
description: "Use when you need to preserve the meaning and lineage of survey and administrative observations."
---

# Audit social-data provenance and units

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify source organizations, authorized access, release versions and codebooks.
2. Declare person, household, tax-unit, establishment, document and area keys before linking records.
3. Separate collection date, event date, reference period and publication date.
4. Validate duplicates, join cardinality, structural missing codes and disclosure-safe outputs.
5. Save original sources, transformations and cohort counts with reproducible snapshot identities.

## Checks and failure handling

- Never infer that household, tax unit and family membership are interchangeable; preserve authorized access boundaries for restricted observations.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A provenance dossier, unit/key contract, cohort-flow audit and frozen analysis inputs. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
