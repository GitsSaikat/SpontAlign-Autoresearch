---
name: sa-de-reconcile-batch-and-stream
description: "Use when you need to compare bounded-reference and streaming outputs under aligned event-time and update semantics."
---

# Reconcile batch and streaming results

## Inputs and scope

Frozen event log, streaming pipeline, batch reference and lateness policy. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define identical keys, windows, corrections, nulls and finalization criteria.
2. Replay a bounded log with controlled ordering and simulated failures.
3. Compute an independent batch reference from the same eligible events.
4. Compare provisional and finalized outputs at appropriate checkpoints.
5. Diagnose differences as ordering, late-drop, duplicate, state-expiry or algorithm errors and retain all deviations.

## Checks and failure handling

- A batch reference using future corrections may violate historical streaming availability.
- Floating reductions need declared numerical tolerances.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A reconciliation report, minimized divergences and semantic-equivalence scope. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
