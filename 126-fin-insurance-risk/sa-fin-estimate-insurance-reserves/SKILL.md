---
name: sa-fin-estimate-insurance-reserves
description: "Use when you need to compare reserving methods under explicit loss-development assumptions."
---

# Estimate insurance reserves

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define ultimate-loss and IBNR targets and the valuation information set.
2. Compare supported chain-ladder, Mack, Bornhuetter–Ferguson or other methods with explicit prior assumptions.
3. Inspect development factors, residuals, calendar effects and tail selection.
4. Assess sensitivity to exposure, inflation, sparse cells and prior expected loss.
5. Validate against later observed development on untouched valuation snapshots.

## Checks and failure handling

- A fitted triangle is not independent reserve validation. Tail assumptions and calendar changes can dominate long-duration liabilities.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A reserve-method comparison with development and tail diagnostics. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
