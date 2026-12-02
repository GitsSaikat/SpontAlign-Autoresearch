---
name: sa-de-profile-source-interfaces
description: "Use when you need to establish reliable source semantics before extracting research data."
---

# Profile source interfaces

## Inputs and scope

Authorized API/database/file endpoints, source documentation and expected coverage. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect identity, pagination, ordering, update/deletion behavior and consistency guarantees.
2. Determine rate limits, authentication, snapshot support and schema/version exposure.
3. Sample edge cases without exposing credentials and record request/response metadata.
4. Define how source events become research records, including absent versus empty results.
5. Lock the extraction contract and identify inaccessible or undocumented behavior.

## Checks and failure handling

- Public example endpoints do not authorize unrelated access.
- A successful first page does not establish complete extraction.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A source-interface contract, coverage test and extraction risks. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
