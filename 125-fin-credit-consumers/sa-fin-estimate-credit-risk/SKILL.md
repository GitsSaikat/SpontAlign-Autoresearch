---
name: sa-fin-estimate-credit-risk
description: "Use when you need to build and validate credit-risk models on an explicit population."
---

# Estimate calibrated credit risk

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define target population, decision date, predecision features and default horizon.
2. Build interpretable logistic and other supported baselines inside entity/time-separated training workflows.
3. Handle missingness, imbalance and tuning without contaminating evaluation data.
4. Assess discrimination, calibration, loss and subgroup error under realistic prevalence and temporal change.
5. Compare predictive gains with model stability, explanation and consumer consequences before proposing institutional use.

## Checks and failure handling

- High AUC does not establish calibrated PD, fair access or policy suitability. Statistical scores alone do not authorize credit decisions.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A calibrated prediction study with subgroup and temporal validation. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
