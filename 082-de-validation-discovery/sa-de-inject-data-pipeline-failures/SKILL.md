---
name: sa-de-inject-data-pipeline-failures
description: "Use when you need to test recovery and completeness claims through isolated reproducible faults."
---

# Inject controlled pipeline failures

## Inputs and scope

Pipeline state machine, disposable environment, failure points and recovery criteria. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the failure model and protected boundaries before injection.
2. Simulate source interruptions, corrupt files, worker crashes, timeouts and write/checkpoint acknowledgment loss.
3. Preserve fault schedule, logs and durable state before/after each failure.
4. Recover within budget and compare outputs/state with a fault-free reference.
5. State which failures were tested and which guarantees remain unsupported.

## Checks and failure handling

- Never inject faults into production or protected research data without explicit authorization.
- Fault-free success does not establish crash safety.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A fault/recovery matrix, exact divergence evidence and remaining failure envelope. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
