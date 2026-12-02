---
name: sa-ss-fit-social-outcome-models
description: "Use when you need to model social outcomes on appropriate scales."
---

# Fit interpretable social outcome models

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the descriptive or predictive target, unit, outcome support and exposure denominator.
2. Choose documented linear, binary, count or other compatible outcome models.
3. Specify covariates and dependence structures from the design, preserving cluster/time identifiers.
4. Inspect residuals, influential units, separation, collinearity and support for predictions.
5. Translate model results into declared outcome-scale predictions or contrasts with uncertainty.

## Checks and failure handling

- A regression coefficient is causal only with a separate identification argument; count exposure and outcome transformations must be explicit.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A fitted-model record, diagnostics and interpretable predictions or contrasts. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
