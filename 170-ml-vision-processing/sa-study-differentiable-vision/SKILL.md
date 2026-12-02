---
name: sa-study-differentiable-vision
description: "Use when you need to test geometric or image-processing hypotheses with Kornia."
---

# Study differentiable vision

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the visual quantity, image/tensor conventions, geometric model and reference observable.
2. Choose the retained filter, warp, matching or robust-estimation definition and inspect coordinate direction, shapes and dtype/device behavior.
3. Check identity and known-transform fixtures; compare gradients with finite differences where the selected operation is differentiable.
4. Vary nuisance conditions and numerical settings separately, preserving inlier/outlier assumptions and sampling budgets.
5. Challenge the selected explanation with independent scenes or correspondences; distinguish fitting error, numerical behavior and physical geometric adequacy.

## Checks and failure handling

- Coordinate direction, pixel conventions and interpolation affect both values and gradients. A low alignment residual can coexist with a wrong geometric explanation.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A geometric/vision experiment with convention checks, residuals and independent tests. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
