---
name: sa-augment-visual-evidence
description: "Use when you need to test visual augmentation while preserving annotation and scientific meaning."
---

# Augment visual evidence

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the prediction target and which image transformations preserve its meaning in the intended setting.
2. Select the retained composition/target contract and preserve image, mask, box and keypoint identities and coordinate formats.
3. Check one tiny labelled fixture through the transform, including boundary clipping, interpolation, label filtering and replay behavior.
4. Compare augmentation choices inside development splits with identical training budgets and independent subject/scene groups.
5. Freeze the chosen augmentation and test held-out conditions; report whether improvements survive annotation checks and the intended distribution shift.

## Checks and failure handling

- A transformed image is useful evidence only when its label remains valid. Preserve synchronized target transformations and separate training augmentation from evaluation preprocessing.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

An annotation-preserving augmentation specification and controlled generalization study. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
