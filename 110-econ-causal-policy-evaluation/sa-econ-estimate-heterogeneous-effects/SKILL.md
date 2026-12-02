---
name: sa-econ-estimate-heterogeneous-effects
description: "Use when you need to study treatment-effect variation without overfitting policy groups."
---

# Estimate heterogeneous economic effects

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define target treatment contrast, pre-treatment modifiers and ignorability or alternative identification assumptions.
2. Inspect treatment support and overlap by candidate group and retain a common-support target population.
3. Use cross-fitting and group/time-aware sample splitting for nuisance models; keep effect discovery separate from evaluation.
4. Compare honest subgroup or policy-value estimates with uncertainty and correct selection or multiplicity as needed.
5. Check whether heterogeneity survives nuisance choices, poor overlap and measurement error before recommending targeting.

## Checks and failure handling

- A causal forest does not solve unmeasured confounding. Estimated individual effects are not observed person-level ground truth.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

An honest heterogeneity report with overlap, subgroup uncertainty and targeting boundaries. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
