---
name: sa-dgv-audit-label-quality
description: "Use when you need to prioritize suspected label errors using independent predictive evidence."
---

# Audit data and label quality

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the labeling task, ambiguity policy and reference-label provenance.
2. Produce genuinely out-of-sample probabilities or embeddings appropriate to the documented Cleanlab method.
3. Identify suspected label issues, outliers and duplicate-related inconsistencies.
4. Review varied high/low-score cases without automatically replacing rare or difficult labels.
5. Evaluate reviewed corrections on an untouched reference set and preserve disagreement information.

## Checks and failure handling

- A model-label disagreement can expose model error, ambiguity or domain shift as well as a label error.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A label-quality audit, reviewed corrections and independent improvement evidence. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
