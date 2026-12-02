---
name: sa-dgv-select-and-ablate-features
description: "Use when you need to evaluate which feature families add reproducible information."
---

# Select and ablate features fairly

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Group features by mechanism, source and computational cost before testing.
2. Prespecify baselines and family-level additions/removals with matched data and budgets.
3. Run selection entirely within training folds and keep final confirmation unseen.
4. Quantify paired performance changes across independent units, seeds and subgroup slices.
5. Inspect whether gains reflect leakage, missingness proxies or changed cohorts and retain negative ablations.

## Checks and failure handling

- Permutation importance, coefficient size and causal importance answer different questions; correlated features can exchange predictive credit.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A feature-family ablation study, uncertainty record and frozen selected specification. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Feature research and lineage record](templates/feature-study.json)
