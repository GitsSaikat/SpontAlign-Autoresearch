---
name: sa-dgv-analyze-tabular-relationships
description: "Use when you need to estimate statistical relationships with explicit population and uncertainty."
---

# Analyze tabular scientific relationships

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define descriptive or inferential targets, units, denominators and independent observations.
2. Inspect data quality, support and missingness before choosing a model.
3. Use documented statistical/regression methods matched to outcome support and dependence.
4. Check residuals, influential cases, multiple testing and alternative operationalizations.
5. Compare real and synthetic analyses on common estimands and report disagreement with uncertainty.

## Checks and failure handling

- Synthetic-data coefficients need their sampling/synthesis interpretation; preserve the distinction from estimates based on independent real observations.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A statistical analysis specification, diagnostics and target-aligned comparison. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
