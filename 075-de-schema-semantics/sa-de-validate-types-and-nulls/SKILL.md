---
name: sa-de-validate-types-and-nulls
description: "Use when you need to preserve the distinction between missing invalid and meaningful values across data systems."
---

# Validate types and null semantics

## Inputs and scope

Field domains, nullable schemas, source encodings and destination types. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define null, NaN, empty string, sentinel values and invalid parse states separately.
2. Choose nullable/decimal/integer/string representations with explicit ranges and precision.
3. Make coercion failures visible rather than silently converting to missing.
4. Test boolean logic, aggregations, joins and round trips with boundary values.
5. Record backend differences and quarantine data that violates the contract.

## Checks and failure handling

- Null and NaN are not interchangeable.
- CSV inference can lose leading-zero identifiers or precision.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A type/null policy, edge-case fixture and cross-tool compatibility findings. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
