---
name: sa-fin-engineer-financial-measures
description: "Use when you need to construct interpretable financial features without timing leakage."
---

# Engineer financial measures

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Link every feature to a financial construct, mechanism, unit and information-availability time.
2. Define returns, spreads, ratios, rolling windows, price adjustments and text-derived measures explicitly.
3. Fit learned encoders, imputers, scaling and feature selection inside group/time-aware development folds.
4. Validate proxies against independent records and inspect subgroup and regime-dependent measurement error.
5. Ablate feature families under matched samples, costs and budgets; route generic formatting to installed DGV specialists when useful.

## Checks and failure handling

- Predictive importance is not evidence of a causal channel. Overlapping outcome windows and revised inputs can contaminate training.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A construct/feature dictionary, temporal lineage and ablation plan. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
