---
name: sa-de-recover-failed-data-runs
description: "Use when you need to diagnose a failed pipeline and resume without hiding partial or invalid outcomes."
---

# Recover failed data runs

## Inputs and scope

Run logs, input/output manifests, checkpoints and retry budget. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Classify failure as source, schema, transformation, resource, infrastructure or semantic validation.
2. Locate the last durable validated boundary and preserve all partial artifacts.
3. Minimize a reproducible failure without altering protected inputs.
4. Repair one diagnosed cause and replay only justified affected work.
5. Reconcile final outputs and record lost/unrecoverable data, exclusions and the revised prevention rule.

## Checks and failure handling

- Deleting state and rerunning from latest can conceal omissions or change the study.
- Repeated unchanged retries are not diagnosis.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A recovery dossier, reconciled dataset version and next prevention decision. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
