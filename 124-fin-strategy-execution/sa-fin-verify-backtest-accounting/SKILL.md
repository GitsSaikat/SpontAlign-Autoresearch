---
name: sa-fin-verify-backtest-accounting
description: "Use when you need to check trading simulation cash, positions and P&L."
---

# Verify backtest accounting

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define order timing, fill rules, positions, settlement, fees, financing and corporate actions.
2. Replay a tiny buy/hold/sell example and independently reconcile cash, holdings and total equity.
3. Test rejected orders, insufficient cash, short positions, partial trades and final liquidation as supported.
4. Compare engines only after matching conventions and report unresolved differences.
5. Freeze the verified accounting configuration before evaluating candidate strategies.

## Checks and failure handling

- Signals, orders and fills are distinct events. Equity changes must reconcile with trades, cash flows, costs and valuation.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A replayable transaction ledger and independent accounting checks. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
