---
name: sa-ss-compare-social-predictors
description: "Use when you need to evaluate predictive models on realistic social deployment targets."
---

# Compare social prediction models fairly

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define prediction time, information available then, target population and decision-relevant loss.
2. Split at person, household, institution, geography and time levels needed to prevent shared-source leakage.
3. Compare simple and AI-assisted models under the same training information and tuning budget.
4. Evaluate calibration, error distributions and subgroup performance on a protected test cohort.
5. Audit distribution change and report predictive evidence separately from explanatory and causal claims.

## Checks and failure handling

- Random row splits can leak people, institutions or future information; keep tuning away from the final cohort.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A frozen prediction benchmark, calibration/error analyses and a population-scoped comparison. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
