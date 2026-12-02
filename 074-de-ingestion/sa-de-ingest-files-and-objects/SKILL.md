---
name: sa-de-ingest-files-and-objects
description: "Use when you need to acquire file datasets with explicit completeness version and storage assumptions."
---

# Ingest files and object storage

## Inputs and scope

Authorized paths, object metadata, listing semantics and expected file inventory. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Create an immutable inventory of paths, versions and content hashes where feasible.
2. Distinguish listing discovery from a stable input snapshot and incomplete uploads.
3. Read through supported fsspec/Arrow adapters with bounded chunks and explicit encoding/compression.
4. Validate per-file schema and checksum before publishing processed outputs.
5. Test missing, changed, truncated and duplicate objects and preserve a partial-state report.

## Checks and failure handling

- Object ETags are not universal content hashes.
- A multi-object listing need not represent one atomic snapshot.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A file acquisition manifest and verified or qualified input snapshot. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
