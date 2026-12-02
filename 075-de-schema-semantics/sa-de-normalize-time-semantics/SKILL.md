---
name: sa-de-normalize-time-semantics
description: "Use when you need to make event time availability time and time zones explicit in research datasets."
---

# Normalize temporal semantics

## Inputs and scope

Timestamp fields, source locale, sampling cadence and intended temporal queries. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify event, ingestion, publication, correction and decision times separately.
2. Define UTC normalization while retaining original zone/offset metadata when needed.
3. Specify interval closure, resolution, daylight-saving ambiguity and nonexistent-time policy.
4. Test resampling, window boundaries and temporal joins on adversarial clocks.
5. State exactly which timestamp supports each causal or predictive claim.

## Checks and failure handling

- UTC conversion alone does not establish information availability.
- Naive timestamps cannot be safely localized without a source convention.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A temporal contract and boundary-case validation record. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
