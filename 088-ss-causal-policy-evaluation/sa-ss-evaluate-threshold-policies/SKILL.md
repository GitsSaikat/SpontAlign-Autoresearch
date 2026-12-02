---
name: sa-ss-evaluate-threshold-policies
description: "Use when you need to evaluate interventions assigned around eligibility cutoffs."
---

# Evaluate threshold-based social policies

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the running variable, cutoff, eligibility rule, treatment receipt and local estimand.
2. Inspect support, sorting, covariate patterns and implementation around the cutoff.
3. Use documented bandwidth and bias-corrected estimation; distinguish sharp and fuzzy designs.
4. Compare prespecified bandwidths, functional choices and local-randomization analyses where their assumptions apply.
5. Assess power and multiple-cutoff pooling only with an explicit target and comparable assignment rules.

## Checks and failure handling

- A density test is one diagnostic; it cannot verify every RD assumption or justify extrapolation far from the cutoff.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A cutoff-design dossier, robust local effects, diagnostic plots and scoped interpretation. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
