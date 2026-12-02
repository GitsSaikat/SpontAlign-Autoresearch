---
name: sa-econ-harmonize-prices-and-units
description: "Use when you need to make economic quantities comparable without changing their meaning."
---

# Harmonize economic prices and units

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify currency, price basis, base year, stock or flow status, denominator and seasonal-adjustment convention.
2. Choose deflation, exchange-rate or PPP conversion according to the estimand; preserve unconverted values and conversion sources.
3. Distinguish levels, log changes, percentage changes and percentage points; document annualization and frequency aggregation.
4. Check conversion identities and a hand-calculated example, including rebasing and population denominators.
5. Propagate conversion uncertainty where material and compare conclusions under justified alternative deflators or denominators.

## Checks and failure handling

- PPP and market exchange rates answer different questions. Summing a stock across periods generally changes its meaning.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A measurement dictionary and replayable unit-conversion lineage. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
