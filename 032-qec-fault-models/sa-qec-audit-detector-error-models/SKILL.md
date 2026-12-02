---
name: sa-qec-audit-detector-error-models
description: "Use when you need to check that a detector error model preserves the relevant circuit fault information."
---

# Audit detector error models

## Inputs and scope

Circuit, DEM conversion options, original fault channels, target decoder, and observables. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Record circuit-to-DEM options and distinguish exact conversion, approximations, and graphlike decompositions.
2. Inspect detection-event arity, logical-only faults, separators, repeats, and parameter normalization.
3. For tiny circuits compare enumerated or sampled circuit detector/logical statistics with model predictions.
4. Check decoder representability and what correlations may be lost or handled specially during decomposition.
5. Preserve the original circuit and undecomposed model alongside any decoder-specific representation.

## Checks and failure handling

- Successful DEM loading does not prove physical-model equivalence.
- Do not silently enable disjoint-error approximations or discard hyperedges to satisfy a matching decoder.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

DEM conversion audit, graph/correlation checks, tiny-case comparisons, and declared approximations. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
