---
name: sa-qec-estimate-thresholds
description: "Use when you need to study finite-size crossings and threshold evidence under a declared code/noise/decoder family."
---

# Estimate QEC thresholds carefully

## Inputs and scope

Code family/distances, rounds scaling, physical noise axis, decoder, independent counts, and fit budget. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define threshold versus pseudothreshold and freeze noise, decoder information, boundaries, and time scaling across sizes.
2. Select an initial physical-noise grid from pilot evidence and keep final fitting/confirmation choices separate.
3. Collect size-dependent logical failure counts with uncertainty and inspect crossing drift and insufficient-error regimes.
4. Compare justified fit forms and sensitivity to size/rate windows; retain likelihood/count data and failed fits.
5. Confirm the relevant trend with new samples/sizes where feasible and limit claims to supported scaling evidence.

## Checks and failure handling

- A crossing of two small sizes does not establish an asymptotic threshold.
- Rates measured over different round counts cannot be compared as if they had identical temporal exposure.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Threshold protocol, count-based curves, fit/window sensitivity, and scoped threshold or inconclusive result. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
