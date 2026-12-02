---
name: sa-econ-analyze-spatial-economic-effects
description: "Use when you need to model regional dependence with transparent spatial structure."
---

# Analyze spatial economic effects

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define regions, boundaries, outcome support and the economic interaction mechanism.
2. Construct and document spatial weights, neighbors, normalization, isolated units and boundary changes.
3. Distinguish spatial lag, error and endogenous-interaction models and their identifying assumptions.
4. Estimate supported specifications and report direct, indirect and total impacts where applicable.
5. Check sensitivity to weights, aggregation and endogenous geography and compare regional distributional outcomes.

## Checks and failure handling

- Spatial correlation does not identify spillovers. Coefficients in spatial feedback models generally differ from total impacts.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A spatial design, weights audit and impact-sensitivity report. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
