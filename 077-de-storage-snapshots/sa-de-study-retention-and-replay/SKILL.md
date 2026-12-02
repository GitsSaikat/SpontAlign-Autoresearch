---
name: sa-de-study-retention-and-replay
description: "Use when you need to preserve the data and metadata needed to reproduce research under evolving storage."
---

# Study retention and replay guarantees

## Inputs and scope

Protected snapshots, lineage, legal/project retention requirements and storage budgets. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inventory every snapshot dependency, including raw data, schemas, code, catalogs and credentials/access conditions.
2. Distinguish reproducibility needs from storage compaction or garbage-collection candidates.
3. Simulate retention and reader behavior on a disposable copy.
4. Establish restore/replay tests and measure the effect of expired versions.
5. Propose a reviewed retention policy without deleting protected artifacts automatically.

## Checks and failure handling

- Compaction must preserve content semantics and supported historical access.
- Never infer that an object is unnecessary solely from filename or size.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A dependency-aware retention plan, restore evidence and protected-artifact list. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
