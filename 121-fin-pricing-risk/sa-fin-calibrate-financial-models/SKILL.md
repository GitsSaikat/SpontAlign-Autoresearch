---
name: sa-fin-calibrate-financial-models
description: "Use when you need to estimate pricing-model parameters without hiding identification or numerical failures."
---

# Calibrate financial models

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define calibration instruments, target quotes, bid-ask tolerances, objective weights and parameter domains.
2. Distinguish fixed assumptions from estimated parameters and inspect identifiability and sensitivity.
3. Fit with declared starts, bounds, solver tolerances and finite retry budget.
4. Retain all convergence failures and compare parameter stability across starts and plausible quote perturbations.
5. Evaluate untargeted instruments or dates and separate calibration fit from predictive validation.

## Checks and failure handling

- A low calibration objective can coexist with unstable parameters and poor hedging. Do not discard failed starts to claim robust convergence.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A calibration dossier with fit, parameter uncertainty and untargeted checks. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
