---
name: sa-econ-model-economic-volatility
description: "Use when you need to estimate volatility and risk under explicit distributional assumptions."
---

# Model economic and financial volatility

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define return or growth construction, mean model, time scale and risk target.
2. Fit parsimonious volatility families and documented innovation distributions after checking data scaling.
3. Inspect persistence, residual dependence, tail behavior, boundary estimates and numerical convergence.
4. Backtest volatility, quantiles or risk forecasts out of sample with dependence-aware uncertainty.
5. Compare stress regimes and forecast horizons; keep model-based risk and empirically validated coverage distinct.

## Checks and failure handling

- A volatility model does not establish loss probabilities in an untested regime. Return scaling changes parameter magnitudes.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A volatility specification, tail diagnostics and out-of-sample risk assessment. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
