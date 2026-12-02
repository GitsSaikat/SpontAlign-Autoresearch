---
name: sa-ss-estimate-survey-populations
description: "Use when you need to produce population and subgroup estimates using the actual survey design."
---

# Estimate weighted population quantities

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Instantiate the design from weights, strata, clusters and documented replicate information.
2. Define totals, means, proportions and contrasts with clear denominators and missing-value rules.
3. Use documented domain/subset operations preserving design structure for subgroup estimates.
4. Check a tiny weighted calculation independently and reconcile replicate versus supplied design conventions.
5. Report estimates and design-aware intervals with sample counts, weighted denominators and small-domain diagnostics.

## Checks and failure handling

- Do not fit an unweighted analysis to a weighted population question or treat raw observations as independent primary sampling units.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A reproducible population-estimate table, design specification and denominator audit. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
