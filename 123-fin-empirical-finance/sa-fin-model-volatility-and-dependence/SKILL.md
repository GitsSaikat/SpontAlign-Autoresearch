---
name: sa-fin-model-volatility-and-dependence
description: "Use when you need to study financial volatility and changing asset dependence."
---

# Model volatility and dependence

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define mean model, return scale, innovation assumptions and univariate/multivariate risk target.
2. Fit parsimonious supported volatility models with recorded constraints and starts.
3. Check persistence, boundary estimates, residual tails, dynamic correlations and numerical convergence.
4. Validate forecasts, quantiles or portfolio implications on time-separated data.
5. Stress distributional and dependence assumptions, retaining crisis and failed-fit periods.

## Checks and failure handling

- A fitted correlation process does not certify joint tail risk. Model feasibility and forecast calibration need separate checks.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A volatility/dependence dossier with out-of-sample and tail diagnostics. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
