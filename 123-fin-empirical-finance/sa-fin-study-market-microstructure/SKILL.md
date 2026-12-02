---
name: sa-fin-study-market-microstructure
description: "Use when you need to investigate liquidity, jumps and intraday financial mechanisms."
---

# Study market microstructure

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define venue, trade/quote fields, timestamp ordering, sampling and trading-session boundaries.
2. Clean and match observations using explicit rules, preserving excluded trades and quote conditions.
3. Estimate supported liquidity, realized-risk or jump quantities under documented noise assumptions.
4. Compare sampling frequencies, synchronization choices and market regimes on matched observations.
5. Use order-flow or institutional variation to discriminate information, inventory and mechanical-measurement explanations.

## Checks and failure handling

- Observed quote changes or realized jumps need not identify informed trading. Cleaning and synchronization can create apparent effects.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A microstructure measurement and mechanism study with sampling sensitivity. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
