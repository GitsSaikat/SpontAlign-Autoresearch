---
name: sa-de-prevent-research-data-leakage
description: "Use when you need to construct features cohorts and splits using only information permitted at each research decision."
---

# Prevent research data leakage

## Inputs and scope

Research protocol, protected splits, entity groups, time axes and feature lineage. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the unit and time of prediction/decision and the information available then.
2. Audit availability timestamps, label windows, entity overlap and derived-feature dependencies.
3. Fit imputers, encoders and data-driven filters only on authorized training partitions.
4. Construct group/temporal split rules and test boundary, correction and backfill cases.
5. Freeze lineage and split manifests and challenge transformations that use future or protected information.

## Checks and failure handling

- An as-of join on event time can leak if publication time is later.
- Dataset-level normalization can leak held-out information.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A leakage audit, corrected feature/split contract and immutable partition record. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
