---
name: sa-ss-audit-social-leakage
description: "Use when you need to prevent shared-source and future-information leakage in AI social research."
---

# Audit social research leakage and dependence

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map persons, households, institutions, documents, repeated waves and derivative labels.
2. Trace every preprocessing, annotation, model-selection and calibration decision to data access.
3. Construct group/time/source-disjoint partitions aligned with the target claim.
4. Audit vocabulary learning, imputation, prompts and nuisance fits for protected-cohort access.
5. Freeze revised partitions and rerun affected development work before final confirmation.

## Checks and failure handling

- Human-reference labels derived from the model being evaluated create circular validation; track annotator/model provenance.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A dependency graph, leakage findings, corrected partition manifest and affected-result inventory. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
