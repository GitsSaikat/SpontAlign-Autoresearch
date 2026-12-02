---
name: sa-fin-study-rebalancing-and-liquidity
description: "Use when you need to compare dynamic allocation policies under realistic trading frictions."
---

# Study rebalancing and liquidity

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define decision/execution timing, rebalance schedule, cash flows and liability payments.
2. Model documented fees, spread, turnover, borrow/holding costs and participation constraints.
3. Compare static and adaptive policies under matched information and a common accounting engine.
4. Evaluate liquidity stress, missed trades, withdrawals and regime changes on independent periods.
5. Report net performance, solvency/service outcomes, turnover and group/beneficiary consequences separately.

## Checks and failure handling

- Assumed liquidity and frictionless rebalancing can dominate a simulated gain. A static cost coefficient is an assumption requiring sensitivity.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A dynamic policy comparison with accounting and liquidity stress checks. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
