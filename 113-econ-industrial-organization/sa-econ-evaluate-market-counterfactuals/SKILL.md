---
name: sa-econ-evaluate-market-counterfactuals
description: "Use when you need to simulate pricing, merger and entry scenarios."
---

# Evaluate market counterfactuals

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define baseline market structure, ownership, conduct, marginal costs and proposed intervention.
2. Verify demand/supply consistency and whether the model identifies the required cost and substitution objects.
3. Solve supported equilibrium counterfactuals with recorded starts, constraints and residual checks.
4. Compare prices, quantities, consumer surplus, profits and government revenue by population group.
5. Stress conduct, market definition, entry, pass-through and outside-option assumptions before recommendation.

## Checks and failure handling

- Consumer surplus is conditional on utility and income assumptions. A static merger model may omit entry, innovation or quality responses.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A market-scenario comparison with conduct and welfare sensitivity. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
