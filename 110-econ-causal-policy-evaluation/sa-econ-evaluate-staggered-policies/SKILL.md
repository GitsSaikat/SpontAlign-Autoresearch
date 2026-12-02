---
name: sa-econ-evaluate-staggered-policies
description: "Use when you need to estimate cohort-time effects under credible comparison groups."
---

# Evaluate staggered policy adoption

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Build an adoption cohort table; identify never-treated, not-yet-treated, anticipation windows and treatment reversals.
2. Define group-time ATT, target population and aggregation weights; justify conditional or unconditional parallel trends.
3. Establish overlap and pre-treatment covariates, then estimate supported cohort-time effects with assignment-level uncertainty.
4. Inspect event-time support and simultaneous intervals; compare cohort composition across horizons.
5. Run sensitivity to trend violations and comparison groups; report heterogeneous effects before any aggregate policy claim.

## Checks and failure handling

- A two-way-fixed-effects coefficient can mix inappropriate comparisons under heterogeneous effects. Pretrend non-rejection does not verify parallel trends.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

Cohort-time effects, aggregation definitions and a sensitivity-qualified conclusion. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
