---
name: sa-fin-construct-financial-curves
description: "Use when you need to build discount, forward and credit curves with verified conventions."
---

# Construct financial curves

## Inputs and scope

Start from the financial question, institutional setting, affected people, available data/code and prior decisions. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the finance scientific contract](references/fin-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the scientific or institutional decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify valuation date, quote instruments, currencies, collateral regime and calendar/day-count conventions.
2. Choose supported curve families, interpolation, bootstrapping order and multi-curve dependencies.
3. Check quote units, instrument coverage and calibration residuals on a small curve.
4. Reprice calibration instruments and inspect implied forwards, extrapolation and sensitivity to interpolation or sparse quotes.
5. Compare independently calculated cash-flow present values and freeze curve inputs and settings.

## Checks and failure handling

- Fitting quoted instruments does not validate extrapolated rates or justify mixing collateral and funding assumptions.
- Verify a tiny supported case before scale-up. Diagnose discrepancies within declared time/cost/candidate caps and at most two diagnosed retries for a new configuration. Preserve failed, adverse and inconclusive outcomes and record amendments.
- Separate measurements, causal assumptions, conditional model predictions and normative judgments. Examine effects on affected people, essential services and public risk even when private returns improve.

## Deliverable

A curve specification, repricing audit and sensitivity record. Record actual commands, versions, resources, evidence level, artifact identities, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Financial study record](templates/study-record.json)
- [Institutional policy options record](templates/policy-options.json)
