---
name: sa-econ-interpret-economic-effects
description: "Use when you need to translate fitted models into meaningful economic contrasts."
---

# Interpret economic effects and elasticities

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the outcome scale, contrast, reference scenario and target averaging population.
2. Calculate marginal effects, elasticities or discrete changes using the fitted model and correct link function.
3. State whether averaging uses observed, standardized or survey-weighted covariates.
4. Propagate parameter covariance through nonlinear contrasts and retain uncertainty for subgroup comparisons.
5. Compare absolute effects, relative effects and baseline risks or levels; identify extrapolation outside observed support.

## Checks and failure handling

- A statistically different coefficient need not imply a practically important welfare improvement. A ratio near a zero denominator can be unstable.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A contrast table with scale, averaging rule, support and uncertainty. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
