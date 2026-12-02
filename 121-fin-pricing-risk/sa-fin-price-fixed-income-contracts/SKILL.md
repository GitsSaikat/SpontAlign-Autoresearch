---
name: sa-fin-price-fixed-income-contracts
description: "Use when you need to value bonds and swaps with transparent cash-flow accounting."
---

# Price fixed-income contracts

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define contract terms, schedule, payment conventions, settlement, notional and discounting.
2. Generate cash flows and inspect coupons, accrued interest, principal exchanges and stub periods.
3. Compute present value and yield/rate measures under supported methods and distinguish clean/dirty prices.
4. Check a zero-coupon or simple swap case by hand and verify par repricing and notional scaling.
5. Compare market quotes and model values with bid-ask and convention uncertainty before interpreting discrepancies.

## Checks and failure handling

- A yield-to-maturity comparison and a discount-curve valuation answer different questions.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A cash-flow ledger and verified valuation with convention lineage. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
