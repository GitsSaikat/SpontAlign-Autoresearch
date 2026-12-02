---
name: sa-dgv-engineer-tabular-features
description: "Use when you need to construct robust numerical and categorical features."
---

# Engineer tabular research features

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare numeric/categorical roles, exposure denominators and legitimate domain transformations.
2. Build imputation, encoding, scaling and interaction steps within a fitted training-only pipeline.
3. Handle unseen categories and missing indicators using explicit policies.
4. Verify units, invalid ratios, sparse representations and output feature names on edge cases.
5. Evaluate features through matched baselines and grouped/time-aware validation with equal tuning budgets.

## Checks and failure handling

- Fit imputation, categories and scaling inside each training fold; a global fit leaks evaluation distribution information.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A reproducible fitted feature pipeline, feature dictionary and ablation evidence. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Feature research and lineage record](templates/feature-study.json)
