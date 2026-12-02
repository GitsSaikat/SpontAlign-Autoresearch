---
name: sa-fin-model-insurance-losses
description: "Use when you need to study frequency, severity and aggregate insurance losses."
---

# Model insurance loss distributions

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define exposures, event counts, severities, limits, deductibles and observation thresholds.
2. Fit supported frequency/severity or aggregate models accounting for censoring/truncation as appropriate.
3. Check empirical support, tail fit and dependence instead of selecting solely by in-sample likelihood.
4. Simulate aggregate losses with explicit policy terms and compare tractable cases independently.
5. Propagate parameter and tail-model uncertainty into liability/risk conclusions.

## Checks and failure handling

- Independent frequency and severity are modeling assumptions. Extrapolated extreme quantiles need explicit uncertainty and scope.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A loss-model dossier with contract terms and tail sensitivity. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
