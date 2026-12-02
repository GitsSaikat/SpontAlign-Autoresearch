---
name: sa-fin-model-contagion-and-fire-sales
description: "Use when you need to test financial transmission mechanisms in systemic stress."
---

# Model contagion and fire sales

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define default, loss-sharing, collateral, margin, price impact and liquidity transmission equations.
2. Specify balance sheets, shocks, time ordering, constraints and equilibrium/clearing assumptions.
3. Check a tiny network by hand, including zero-exposure and no-shock cases.
4. Stress network uncertainty, common exposures, fire-sale feedback and alternate clearing rules.
5. Report system losses, payment/service disruption and public/household incidence alongside bank-level outcomes.

## Checks and failure handling

- Graph operations do not supply a validated contagion mechanism. Common-shock correlation and endogenous transmission must be distinguished.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A verified transmission model and conditional systemic-risk study. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
