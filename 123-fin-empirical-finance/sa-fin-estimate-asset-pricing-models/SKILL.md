---
name: sa-fin-estimate-asset-pricing-models
description: "Use when you need to test financial factor models with consistent returns and inference."
---

# Estimate asset-pricing models

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define test assets, factors, excess-return construction, currencies, frequency and sampling period.
2. Check alignment, portfolio formation dates, factor methodology and historical revisions.
3. Estimate supported time-series or cross-sectional models and record traded/nontraded factor assumptions.
4. Use uncertainty appropriate to serial/cross-sectional dependence and estimated inputs.
5. Compare economic magnitude, pricing errors and untargeted assets while retaining all factor/specification searches.

## Checks and failure handling

- A significant factor premium is not evidence that a factor is causal, novel or implementable after costs.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

An asset-pricing design, estimation record and selection-aware interpretation. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
