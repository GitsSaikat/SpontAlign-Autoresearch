---
name: sa-fin-price-financial-derivatives
description: "Use when you need to compare derivative valuation methods under explicit model assumptions."
---

# Price financial derivatives

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify payoff, exercise, settlement, underlying, dividends, funding, volatility and measure.
2. Choose a documented analytic, lattice, PDE or Monte Carlo method appropriate to the contract.
3. Check payoff bounds, put-call or other applicable identities and tractable limiting cases.
4. Refine time/state grids or simulation paths and separate numerical bias from sampling error.
5. Compare engines and quotes under matched assumptions; state where model risk dominates numerical agreement.

## Checks and failure handling

- Two engines sharing a model or backend are not fully independent validation. Agreement with a quote need not identify the model.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A payoff/model/engine record and converged valuation comparison. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
