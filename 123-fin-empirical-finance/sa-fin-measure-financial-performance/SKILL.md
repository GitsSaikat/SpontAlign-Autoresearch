---
name: sa-fin-measure-financial-performance
description: "Use when you need to calculate interpretable risk-adjusted financial outcomes."
---

# Measure financial performance

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define returns versus P&L, benchmark, risk-free series, cash flows, frequency and cost basis.
2. Compute documented return, drawdown and downside metrics with explicit annualization and compounding.
3. Check hand-calculated examples, missing observations and zero/negative denominator behavior.
4. For VaR and expected shortfall, define the loss sign, horizon, tail probability and estimation window; assess exception frequency/dependence or documented tail-score diagnostics on untouched periods.
5. Quantify uncertainty under serial dependence and independent unit structure.
6. Report net gains, tails, exposure and benchmark sensitivity; distinguish selected backtest metrics from confirmed performance.

## Checks and failure handling

- Sharpe ratios with different sampling, leverage, smoothing or cost conventions may not be comparable.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A metric-definition ledger and uncertainty-aware performance report. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
