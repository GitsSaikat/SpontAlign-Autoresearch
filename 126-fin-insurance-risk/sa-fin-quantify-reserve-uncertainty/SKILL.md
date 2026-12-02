---
name: sa-fin-quantify-reserve-uncertainty
description: "Use when you need to separate process, parameter and model uncertainty in reserves."
---

# Quantify reserve uncertainty

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the predictive reserve quantity, horizon and uncertainty components.
2. Choose supported stochastic or bootstrap methods matched to development assumptions.
3. Check residual/resampling rules and preserve origin/calendar dependence where required.
4. Compare intervals and tail results under development, inflation and model alternatives.
5. Backtest predictive coverage across genuinely later valuations and retain adverse reserve development.

## Checks and failure handling

- A bootstrap interval is conditional on its fitted/resampling model; it does not cover every structural change.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

An uncertainty decomposition and predictive-coverage study. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
