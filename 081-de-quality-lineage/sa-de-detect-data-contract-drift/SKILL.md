---
name: sa-de-detect-data-contract-drift
description: "Use when you need to distinguish source semantic changes from expected variation and pipeline faults."
---

# Detect data and contract drift

## Inputs and scope

Baseline snapshots, schema/domain contracts, monitoring windows and independent units. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Monitor schema, identity, coverage, units, missingness and distributions at appropriate boundaries.
2. Define alert thresholds and multiplicity/seasonality considerations before confirmation.
3. Check source versions and pipeline changes before attributing shifts to the studied phenomenon.
4. Reproduce alerts on frozen windows and test benign/adversarial changes.
5. Record action, false-positive costs and downstream research impact.

## Checks and failure handling

- Distribution shift alone does not identify its cause.
- Automatic threshold changes can hide genuine contract violations.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A drift hypothesis, diagnostic evidence and justified response policy. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
