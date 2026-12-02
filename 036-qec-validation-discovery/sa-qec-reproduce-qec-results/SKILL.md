---
name: sa-qec-reproduce-qec-results
description: "Use when you need to reproduce a published or supplied QEC study and explain deviations."
---

# Reproduce QEC results and diagnose discrepancies

## Inputs and scope

Reference paper/code/data, exact source versions, intended reproduction scope, and compute budget. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Extract code/circuit, noise, rounds, decoder settings, logical-rate units, selection rules, and required assets from original sources.
2. Establish small correctness cases and compare reference files/hashes before expensive sampling.
3. Reproduce a bounded subset with matching conditions and distinguish exact numerical reproduction from an independent replication.
4. Decompose discrepancies into conventions, model access, implementation, statistics, environment, and undocumented assumptions.
5. Report both matched and unresolved cases and preserve adaptations instead of silently claiming the original result.

## Checks and failure handling

- A documentation example is not necessarily a reproduction of the associated paper.
- Do not fabricate unavailable reference counts or treat a release-note speed claim as local evidence.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Reproduction matrix, versions/artifacts, matched checks, deviations, and discrepancy report. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
