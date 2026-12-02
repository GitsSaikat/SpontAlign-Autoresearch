---
name: sa-de-select-minimal-data-stack
description: "Use when you need to choose data tools according to semantics scale and operational requirements."
---

# Select a minimal data stack

## Inputs and scope

Data volume/shape, latency, storage, existing infrastructure and authorized access. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define required operations and resource constraints before selecting tools.
2. Prefer a small local route when it meets correctness and memory needs; assess distributed/streaming systems only for concrete requirements.
3. Compare Arrow/Parquet interchange, SQL/DataFrame execution, orchestration and validation interfaces.
4. Inspect pinned versions, optional drivers and native dependencies; test a tiny round trip.
5. Record why each dependency is needed and isolate incompatible environments.

## Checks and failure handling

- Installing all twenty tools is not required.
- Lazy execution and streaming support depend on the operations and installed version.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A justified stack decision, compatibility matrix and calibrated minimal path. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
