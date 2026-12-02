---
name: sa-ss-match-and-weight-observational-studies
description: "Use when you need to construct comparable observed groups for a declared causal target."
---

# Match and weight observational social studies

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define ATE, ATT or another target population and select pre-treatment covariates from a causal argument.
2. Choose documented matching or weighting methods compatible with treatment and sampling structure.
3. Inspect overlap, standardized differences, distributional balance and weight concentration without looking for favorable effects.
4. Freeze preprocessing and fit an outcome analysis with uncertainty appropriate to the chosen procedure.
5. Assess sensitivity to plausible preprocessing choices and remaining unmeasured confounding.

## Checks and failure handling

- Balance on observed variables does not establish balance on omitted causes; changing the retained sample may change the target estimand.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A preprocessing design, balance/overlap diagnostics and target-specific effect estimates. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
