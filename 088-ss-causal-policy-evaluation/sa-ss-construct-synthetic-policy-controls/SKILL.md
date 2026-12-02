---
name: sa-ss-construct-synthetic-policy-controls
description: "Use when you need to study comparative policy effects with explicit panel support."
---

# Construct synthetic policy comparisons

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define treated units, donor pool, common intervention date and balanced pre/post outcome matrix.
2. Screen donor eligibility using pre-intervention information and record contamination risks.
3. Fit the documented synthdid estimator and inspect unit/time weights and pre-period fit.
4. Use documented inference and deliberate placebo or leave-donor-out comparisons with their reference sets stated.
5. Compare the result against simple panel baselines and preserve uncertainty under alternative donor choices.

## Checks and failure handling

- Use the documented common-onset block treatment structure; favorable pre-fit does not alone identify the counterfactual.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A panel specification, donor/weight audit, effect estimate and placebo/sensitivity evidence. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
