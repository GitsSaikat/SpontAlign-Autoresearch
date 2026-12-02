---
name: sa-econ-analyze-multivariate-dynamics
description: "Use when you need to estimate joint economic dynamics and distinguish reduced-form from structural shocks."
---

# Analyze multivariate economic dynamics

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define variable transformations, lag timing, integration properties and the economic system boundary.
2. Estimate a supported VAR, VECM, dynamic-factor or state-space model with transparent lag and rank selection.
3. Check stability, residual dependence, cointegration assumptions and estimation sample.
4. For impulse responses, state shock scale and identifying ordering or restrictions; separate reduced-form innovations from causal shocks.
5. Compare responses and forecasts under alternative justified identification and parameter uncertainty.

## Checks and failure handling

- A Cholesky ordering encodes assumptions. An impulse response is not automatically a causal policy effect.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A multivariate dynamic record with identified-shock assumptions and sensitivity. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
