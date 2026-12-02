---
name: sa-de-design-data-quality-checks
description: "Use when you need to translate scientific assumptions into meaningful data validation gates."
---

# Design research data-quality checks

## Inputs and scope

Data contract, study estimand, expected failure modes and acceptable error policy. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose schema, identity, range, relationship and domain checks linked to downstream claims.
2. Separate hard failures, quarantines, warnings and scientifically acceptable exceptions.
3. Implement supported Pandera/GX/asset checks and verify tiny valid/invalid fixtures.
4. Retain failed-row identities and representative diagnostics without leaking sensitive data.
5. Measure false alarms and silent failures and revise checks through explicit evidence.

## Checks and failure handling

- A passing schema does not establish absence of leakage, selection bias or bad measurements.
- Removing failed rows changes the cohort and requires an impact report.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A quality suite, severity policy and validation/exclusion ledger. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
