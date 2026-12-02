---
name: sa-econ-estimate-discrete-choice
description: "Use when you need to model individual choice with justified utility and normalization."
---

# Estimate economic discrete-choice models

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define choice sets, availability, respondent/panel identifiers, sampling and outcome coding.
2. Specify utility, scale and reference normalizations with an economic interpretation for each parameter.
3. Compare supported multinomial, nested and mixed-logit specifications and check identification and simulation draws.
4. Validate likelihood, uncertainty and out-of-sample choices without splitting repeated respondents across folds.
5. Compute willingness-to-pay and elasticities with denominator uncertainty and examine distributional heterogeneity.

## Checks and failure handling

- Utility scale is normalized, not directly observed welfare. A near-zero cost coefficient makes willingness-to-pay ratios unstable.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A choice-model dossier with normalization, predictive checks and interpretable contrasts. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
