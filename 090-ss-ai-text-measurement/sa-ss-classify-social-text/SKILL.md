---
name: sa-ss-classify-social-text
description: "Use when you need to evaluate supervised text measures and document scales."
---

# Classify and scale social text

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define labels or scale anchors and the social meaning of the resulting score.
2. Build source-aware training and evaluation partitions with representative reference labels.
3. Fit documented classification or scaling operations and compare simple lexical baselines.
4. Inspect class imbalance, calibration, anchor dependence and subgroup/source errors.
5. Validate substantive conclusions under alternative preprocessing and measured misclassification scenarios.

## Checks and failure handling

- An ideological or attitudinal scale needs external interpretive evidence; corpus-relative scores may change when the corpus changes.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A validated text-measure model, anchor/label lineage and interpretation-sensitive robustness study. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
