---
name: sa-de-freeze-research-snapshots
description: "Use when you need to create identifiable dataset versions that can be replayed without consulting mutable latest state."
---

# Freeze reproducible research snapshots

## Inputs and scope

Validated input/output data, source versions, code/config and retention policy. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Enumerate exact object/table versions and transformation/configuration identities.
2. Compute content fingerprints and retain metadata, schema, provenance and allowed exclusions.
3. Publish the manifest only after outputs are durable and validation passes.
4. Test replay using the recorded snapshot rather than current source listings.
5. Protect prior locked snapshots and document any inaccessible external dependency.

## Checks and failure handling

- A hash manifest identifies bytes but does not prove semantic quality.
- A table snapshot identifier is insufficient if retention later removes required files.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A replayable snapshot manifest, retention contract and verification record. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
