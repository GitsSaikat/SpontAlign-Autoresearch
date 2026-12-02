---
name: sa-de-audit-join-cardinality
description: "Use when you need to prevent unintended multiplication or exclusion of research observations."
---

# Audit join cardinality and coverage

## Inputs and scope

Left/right grains, keys, intended relationship and null-match policy. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State expected one-to-one, many-to-one or many-to-many semantics.
2. Measure duplicate key groups and unmatched coverage on both sides.
3. Derive expected row-count behavior and fail on unauthorized expansion.
4. Test null keys, repeated entities, temporal overlap and conflicting versions.
5. Report how unmatched/drop rules change cohort composition and weighting.

## Checks and failure handling

- Join success does not imply correct entity linkage.
- Many-to-many multiplication can inflate sample size and precision claims.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A join contract, cardinality diagnostics and cohort-impact report. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
