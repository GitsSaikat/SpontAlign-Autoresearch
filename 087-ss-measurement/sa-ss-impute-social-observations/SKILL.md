---
name: sa-ss-impute-social-observations
description: "Use when you need to design and assess multiple imputation consistent with a social study."
---

# Impute incomplete social observations

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Distinguish structural skips, refusal, unknown and genuinely missing measurements.
2. Specify predictor roles, outcome/treatment inclusion, cluster structure and passive derived variables.
3. Run documented chained-equation methods with recorded seeds and sufficient iterations checked by traces.
4. Inspect distributions, logical consistency and convergence across imputations.
5. Fit the prespecified analysis within each imputation, pool with documented rules and compare justified missingness scenarios.

## Checks and failure handling

- Never impute structurally inapplicable responses as substantive answers; retain observed/imputed flags and design information.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

An imputation specification, diagnostic record, pooled estimates and missingness sensitivity study. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
