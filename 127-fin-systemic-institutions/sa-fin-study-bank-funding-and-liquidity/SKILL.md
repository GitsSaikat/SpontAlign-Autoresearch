---
name: sa-fin-study-bank-funding-and-liquidity
description: "Use when you need to analyze funding fragility and liquidity protection mechanisms."
---

# Study bank funding and liquidity

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define cash-flow horizons, deposit/funding types, collateral, encumbrance and contingent obligations.
2. Form rival mechanisms involving maturity transformation, confidence, collateral calls and market liquidity.
3. Build supported contractual and behavioral cash-flow scenarios with explicit runoff assumptions.
4. Stress simultaneous withdrawals, haircuts, margin calls and asset-sale constraints without counting the same buffer twice.
5. Compare resilience, credit/service continuity and costs to depositors, borrowers and public backstops.

## Checks and failure handling

- A contractual maturity ladder does not identify behavioral run risk. Regulatory liquidity ratios require detailed applicable rules beyond a landing page.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A funding/liquidity mechanism study and conditional mitigation comparison. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
