---
name: sa-de-audit-missingness-and-selection
description: "Use when you need to determine how ingestion validation and filtering change the represented research population."
---

# Audit missingness and selection bias

## Inputs and scope

Source population, eligibility rules, observed missingness and exclusions. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Trace every exclusion from source to analysis cohort, including failed ingestion and quality checks.
2. Compare missingness and retention across relevant groups/time periods.
3. Distinguish observed associations from assumptions about the missing-data mechanism.
4. Run sensitivity analyses under justified alternative handling policies.
5. Report which scientific conclusions depend on unverifiable selection/missingness assumptions.

## Checks and failure handling

- Imputation does not automatically remove selection bias.
- A smaller cleaner dataset can be less representative.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A cohort flow, missingness diagnostics and sensitivity-qualified interpretation. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
