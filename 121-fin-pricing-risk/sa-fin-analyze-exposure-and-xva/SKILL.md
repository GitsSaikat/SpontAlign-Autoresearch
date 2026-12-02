---
name: sa-fin-analyze-exposure-and-xva
description: "Use when you need to study counterparty exposure and XVA under explicit contracts and scenarios."
---

# Analyze exposure and valuation adjustments

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define trades, counterparties, legal netting sets, collateral terms, margin timing and valuation perspective.
2. Choose supported market/default models and consistent simulation measure, calibration and horizon.
3. Check trade prices, netting, collateral balances and exposure profiles on a tiny portfolio.
4. Compute supported adjustments and stress wrong-way risk, closeout, collateral and funding assumptions.
5. Report parameter/model/numerical uncertainty and distinguish accounting valuation from regulatory capital calculations.

## Checks and failure handling

- Do not assume netting across unverified legal sets. XVA components and regulatory definitions can use different assumptions and are not freely additive.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

An exposure/XVA dossier with contract scope, simulation checks and sensitivities. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
