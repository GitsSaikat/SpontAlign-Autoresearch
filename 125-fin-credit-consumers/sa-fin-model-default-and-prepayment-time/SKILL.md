---
name: sa-fin-model-default-and-prepayment-time
description: "Use when you need to study time-to-event credit outcomes under censoring."
---

# Model default and prepayment timing

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define time origin, event, censoring, observation end and competing outcomes.
2. Choose supported survival models and justify censoring, truncation and proportionality assumptions.
3. Keep repeated borrowers and future covariates outside training contamination.
4. Validate time-dependent discrimination, calibration and survival probabilities on appropriate follow-up.
5. For competing events retrieve a documented suitable method rather than silently treating all alternate events as independent censoring.

## Checks and failure handling

- A hazard ratio is not a default-probability difference. Informative censoring and competing risks can change interpretation.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A survival estimand, censoring audit and time-specific validation report. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
