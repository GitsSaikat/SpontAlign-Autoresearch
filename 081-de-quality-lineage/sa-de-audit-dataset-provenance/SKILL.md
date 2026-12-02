---
name: sa-de-audit-dataset-provenance
description: "Use when you need to establish where research data came from and which versions can actually be reproduced."
---

# Audit dataset provenance and availability

## Inputs and scope

Snapshot manifests, source terms/access, lineage, transformation code and retention. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Reconcile source identifiers, extraction times, versions, hashes and transformation history.
2. Identify mutable endpoints, unavailable historical objects and missing raw inputs.
3. Record applicable access/licensing/consent constraints from actual project evidence without inventing permissions.
4. Test whether an independent replay can recover the claimed dataset.
5. Classify provenance as complete, qualified or blocked and scope availability statements accordingly.

## Checks and failure handling

- A provenance graph cannot recover bytes that were never retained.
- Access to data does not automatically grant redistribution rights.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A provenance/availability report with evidence-linked gaps and replay status. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
