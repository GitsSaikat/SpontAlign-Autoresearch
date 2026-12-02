---
name: sa-de-validate-privacy-and-access-boundaries
description: "Use when you need to keep research pipelines within authorized source destination and disclosure scope."
---

# Validate data access boundaries

## Inputs and scope

Authorized identities, permitted datasets, sensitivity rules and intended outputs. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify credentials, private fields, protected partitions and allowed destinations.
2. Use least-required existing access and avoid logging tokens or raw sensitive records.
3. Test redacted diagnostics and enforce source/destination boundaries on a tiny fixture.
4. Separate necessary internal transformations from any sharing or external service submission.
5. Record actual access failures and continue independent work without escalating permissions silently.

## Checks and failure handling

- Documentation examples do not authorize cloud spending or uploading research data.
- Hashing identifiers does not alone establish anonymization.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An access/redaction contract, checked diagnostics and unresolved authorization needs. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
