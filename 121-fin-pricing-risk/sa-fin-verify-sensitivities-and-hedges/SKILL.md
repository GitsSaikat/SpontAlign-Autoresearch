---
name: sa-fin-verify-sensitivities-and-hedges
description: "Use when you need to test financial risk sensitivities and hedge behavior."
---

# Verify sensitivities and hedges

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define risk factors, bump sizes, quote units and whether curves/models are recalibrated after shocks.
2. Compute documented analytic, automatic-differentiation or finite-difference sensitivities.
3. Compare derivatives using several justified bump sizes and independent small calculations.
4. Construct a feasible hedge including contract size, costs, liquidity and basis risk.
5. Evaluate realized or simulated hedge error across regimes and shocks, retaining nonlinear and tail losses.

## Checks and failure handling

- A Greek is conditional on the risk-factor and recalibration definition. A locally neutral portfolio need not be protected under large shocks.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A sensitivity convention record and hedge-error study. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
