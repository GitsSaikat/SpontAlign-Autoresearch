---
name: sa-train-detection-models
description: "Use when you need to compare object-detection or instance-segmentation hypotheses with MMDetection."
---

# Train detection models

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the detection task, class/annotation policy, scene/subject split, model baseline and compute budget.
2. Resolve the retained compatible configuration and dataset pipeline; verify a tiny batch and labelled inference result.
3. Check box/mask coordinates, resizing, category IDs, ignored regions and checkpoint initialization before training.
4. Compare a bounded model or loss change with matched data, augmentation, budget and selection protocol.
5. Freeze the selected model before independent evaluation; inspect class, object-size and domain outcomes alongside the documented aggregate metric.

## Checks and failure handling

- Keep configuration inheritance and dependency components explicit. Average precision depends on matching and annotation conventions and does not alone establish application utility.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A reproducible detection experiment, frozen configuration and stratified evaluation. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
