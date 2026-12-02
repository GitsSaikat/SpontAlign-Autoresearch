---
name: sa-ss-estimate-heterogeneous-policy-effects
description: "Use when you need to investigate whose outcomes change under an intervention using causal machine learning."
---

# Estimate heterogeneous intervention effects

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare the causal target, confounders, effect modifiers, treatment encoding and target population.
2. Select documented DML, doubly robust or causal-forest definitions and inspect their actual implementation signatures.
3. Keep nuisance fitting and effect evaluation separated by the estimators documented sample-splitting procedure, including group/time constraints.
4. Evaluate average and subgroup effects with overlap, uncertainty, multiplicity and held-out checks.
5. Freeze any targeting rule on development data and assess its value with a justified causal evaluation design.

## Checks and failure handling

- A predicted CATE is an estimated conditional average, not an observed individual treatment effect; predictive outcome accuracy does not validate causal targeting.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A versioned causal-ML analysis, heterogeneity diagnostics and a separately evaluated targeting proposal. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
