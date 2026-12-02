---
name: sa-dgv-synthesize-statistical-microdata
description: "Use when you need to create synthetic microdata with explicit analysis and disclosure targets."
---

# Synthesize statistical research microdata

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the population, intended analyses, sensitive variables and synthetic release unit.
2. Select synthesis order, predictor relationships, categorical rules and missingness handling.
3. Generate independent synthetic versions with recorded settings.
4. Compare intended statistical estimates and documented utility/disclosure diagnostics.
5. Record how inference changes across synthetic datasets and preserve original analytical targets.

## Checks and failure handling

- A synthetic-data analysis requires the chosen synthesis/inference conventions; preserve them alongside fitted coefficients.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A microdata synthesis plan, utility/disclosure evidence and analysis-ready synthetic versions. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
