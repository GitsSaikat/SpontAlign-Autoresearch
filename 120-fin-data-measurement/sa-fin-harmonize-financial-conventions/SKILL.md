---
name: sa-fin-harmonize-financial-conventions
description: "Use when you need to preserve instrument and market meaning across financial calculations."
---

# Harmonize financial conventions

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define currency, notional, price scale, quote type, compounding, day count, calendar and settlement.
2. Distinguish clean/dirty price, accrued interest, discount/forward rates and simple/log/excess returns.
3. Convert to a common convention only where economically justified; retain raw values and conversion lineage.
4. Check boundary dates, holidays, stubs, end-of-month behavior and a hand-computable cash-flow case.
5. Validate units and signs through predictable scaling and round-trip tests before comparing models.

## Checks and failure handling

- One basis point is 0.0001 in decimal rate units; percentage points, percent returns and currency P&L are not interchangeable.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A financial convention dictionary and executable unit/date checks. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
