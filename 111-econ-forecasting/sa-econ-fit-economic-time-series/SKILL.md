---
name: sa-econ-fit-economic-time-series
description: "Use when you need to model economic dynamics with transparent statistical baselines."
---

# Fit economic time-series models

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect frequency, missing periods, seasonality, breaks, transformations and plausible dynamic mechanisms.
2. Fit supported ARIMA, exponential-smoothing or state-space baselines appropriate to the observation process.
3. Use stationarity, cointegration and residual diagnostics with explicit test assumptions and sample limitations.
4. Evaluate multi-horizon forecasts and interval calibration using origin-specific refitting.
5. Compare models under matched information and retain simple models when complexity fails to add reproducible value.

## Checks and failure handling

- Differencing can remove an economically meaningful long-run relation; low in-sample residual variance does not establish forecast skill.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A dynamic-model comparison with diagnostics and out-of-origin evidence. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
