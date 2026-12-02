---
name: sa-fin-estimate-financial-risk-inputs
description: "Use when you need to estimate returns, covariance and tail inputs with honest uncertainty."
---

# Estimate portfolio risk inputs

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define return scale, frequency, asset universe, sample window and available information.
2. Compare simple historical, shrinkage, factor and other documented estimators suited to the data.
3. Check covariance symmetry/positive semidefiniteness, missingness, conditioning and outlier treatment.
4. Evaluate input stability through time-aware resampling and held-out forecast or portfolio implications.
5. Propagate estimation uncertainty into allocations and retain simple estimates when complexity adds no stable value.

## Checks and failure handling

- Estimated expected returns are noisy; optimization can magnify small input errors. Covariance validity does not establish tail-risk adequacy.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A risk-input comparison with uncertainty and allocation sensitivity. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
