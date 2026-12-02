---
name: sa-ss-identify-causal-effects
description: "Use when you need to determine which causal question a proposed social study can identify."
---

# Identify causal social-science estimands

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define treatment versions, outcomes, intervention timing, target population and interference structure.
2. Draw competing causal graphs including selection and measurement processes.
3. Derive adjustment, instrument or design requirements for each target estimand.
4. Exclude post-treatment controls and collider adjustments unless the estimand explicitly requires them.
5. Choose a feasible identification strategy and record assumptions, observable implications and plausible violations.

## Checks and failure handling

- Refutation checks can challenge a model; passing them does not prove unmeasured-confounding assumptions.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A causal graph set, precise estimand, identification argument and discriminating checks. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
