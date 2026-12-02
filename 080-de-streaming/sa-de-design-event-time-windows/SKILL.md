---
name: sa-de-design-event-time-windows
description: "Use when you need to compute windowed results with explicit lateness and completeness assumptions."
---

# Design event-time windows and watermarks

## Inputs and scope

Event timestamps, disorder model, window metric and output update policy. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define fixed/sliding/session boundaries and tie/zone behavior.
2. State what the watermark represents for the chosen source/runner and its validated scope.
3. Configure allowed lateness and triggering/accumulation semantics.
4. Test early, on-time, late and beyond-retention events with corrections.
5. Distinguish provisional outputs from final results and quantify dropped/late contribution.

## Checks and failure handling

- A watermark is not proof that no earlier event will ever arrive.
- Changing trigger or accumulation mode can change result interpretation.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A window/lateness contract and deterministic event-sequence validation. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
