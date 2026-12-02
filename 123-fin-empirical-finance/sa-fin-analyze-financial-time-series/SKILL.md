---
name: sa-fin-analyze-financial-time-series
description: "Use when you need to study financial dynamics with transparent statistical baselines."
---

# Analyze financial time series

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define prices, returns, spreads, frequency and economically meaningful transformations.
2. Inspect stationarity, structural breaks, missing periods and possible long-run relations.
3. Fit supported univariate or multivariate baselines and inspect residual/stability diagnostics.
4. Evaluate forecast performance using origin-specific information and common benchmark targets.
5. Distinguish reduced-form innovations from identified shocks and stress plausible regime changes.

## Checks and failure handling

- Differencing can remove a relevant equilibrium relation. A reduced-form impulse response does not establish a causal policy shock.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A dynamic-model comparison with diagnostics and forecast evidence. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
