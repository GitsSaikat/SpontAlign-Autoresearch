---
name: sa-econ-estimate-product-demand
description: "Use when you need to estimate demand with defensible markets and instruments."
---

# Estimate differentiated-product demand

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define markets, products, outside option, shares, prices and consumer population.
2. Specify utility, heterogeneity, endogenous prices and instrument logic before GMM estimation.
3. Check share construction, instrument rank, integration draws and numerical scaling.
4. Estimate supported demand models and inspect convergence, moments, sensitivity to starts and alternative instruments.
5. Validate elasticities, substitution and untargeted moments; assess consequences for low-income consumers and excluded products.

## Checks and failure handling

- Market size and the outside option affect demand interpretation. Optimization convergence does not establish demand identification.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A demand specification, instrument audit and elasticity validation. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
