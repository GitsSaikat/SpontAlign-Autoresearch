---
name: sa-de-record-research-lineage
description: "Use when you need to connect every research dataset and result to actual source transformation and run identities."
---

# Record research data lineage

## Inputs and scope

Sources, transformations, outputs, scheduler metadata and privacy constraints. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define dataset/job/run identities and versions consistently across systems.
2. Emit supported OpenLineage events/facets with actual input/output and execution status.
3. Link logical dependencies to materialized object/table versions and code/config hashes.
4. Test failed, retried and partial runs and verify lineage against actual artifacts.
5. Record unknown dependencies and redact credentials/private payloads.

## Checks and failure handling

- Emitted lineage is descriptive evidence, not proof of correctness or full provenance.
- A successful job event can be wrong if emitted before data publication.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A verified lineage graph, event record and coverage gaps. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
