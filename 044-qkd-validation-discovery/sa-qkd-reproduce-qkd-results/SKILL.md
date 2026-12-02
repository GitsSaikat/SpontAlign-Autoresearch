---
name: sa-qkd-reproduce-qkd-results
description: "Use when you need to reproduce a QKD study and localize disagreements without hiding changed assumptions."
---

# Reproduce published QKD results

## Inputs and scope

Primary paper, source code/data, exact figure/claim, versions, and access constraints. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Extract protocol, security proof, calibration, finite/asymptotic regime, units, and all figure parameters.
2. Preserve originals and create a bounded reproducible environment; mark unavailable hardware or dependencies.
3. Reproduce the smallest baseline and compare raw counts/intermediate quantities before the final curve.
4. Vary one documented discrepancy at a time and preserve failed attempts and actual compute.
5. Distinguish exact reproduction, approximate replication, independent reimplementation, and an unexecuted plan; scope any contradictory conclusion.

## Checks and failure handling

- Matching a plot with different trust or normalization does not reproduce its security claim.
- Imported experimental data needs provenance and permission without exposing secret material.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Reproduction recipe, assumption/parameter table, actual intermediate outputs, and discrepancy explanation. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
