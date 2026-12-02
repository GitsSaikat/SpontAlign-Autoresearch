---
name: sa-econ-design-economic-forecasts
description: "Use when you need to evaluate economic forecasts under genuine information constraints."
---

# Design real-time economic forecast studies

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define target, frequency, horizon, forecast origin, publication calendar and the operational decision.
2. Build origin-specific information sets and choose expanding or rolling evaluation with time gaps where justified.
3. Include naive and seasonal benchmarks and specify losses, intervals and economically relevant asymmetry.
4. Fit all transformations and tuning within each historical origin; use forecasts of unknown exogenous inputs or label scenarios.
5. Compare by horizon and regime on common targets and quantify forecast uncertainty and dependence in loss differences.

## Checks and failure handling

- Revised-data backtests and unknown future regressors can overstate deployable forecast accuracy.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A forecast protocol, availability audit and matched rolling-origin scorecard. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
