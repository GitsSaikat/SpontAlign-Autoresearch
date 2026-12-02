---
name: sa-econ-measure-inequality-and-poverty
description: "Use when you need to estimate distributional outcomes with meaningful income concepts."
---

# Measure inequality and poverty

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define income or consumption concept, household equivalence scale, reference period, prices and target population.
2. Choose justified poverty lines and inequality measures; specify treatment of zero, negative and top-coded observations.
3. Use sampling weights and design-aware uncertainty and report missingness, noncoverage and top-tail sensitivity.
4. Compare absolute and relative poverty, depth, quantile changes and mean outcomes on consistent populations.
5. Decompose changes where justified and assess whether conclusions depend on thresholds, scales or valuation conventions.

## Checks and failure handling

- A falling Gini can coincide with worsening poverty. Weighting, equivalence scales and negative incomes can change metric interpretation.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A distributional measurement report with sensitivity and uncertainty. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
