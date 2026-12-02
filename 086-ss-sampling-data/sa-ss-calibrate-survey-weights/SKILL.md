---
name: sa-ss-calibrate-survey-weights
description: "Use when you need to align survey weights with sampling and justified population benchmarks."
---

# Construct and calibrate survey weights

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover inclusion probabilities, response status and benchmark definitions for the same target population.
2. Construct base and nonresponse weights, recording models and adjustment cells.
3. Select calibration margins with consistent categories, dates and population coverage.
4. Apply documented calibration or raking and assess extreme weights, balance and effective sample size.
5. Compare primary and prespecified trimming choices with design-aware estimates and retain the untrimmed weights.

## Checks and failure handling

- Calibrating observed margins does not establish exchangeability on unmeasured variables; weight-based effective sample size is a diagnostic, not the design degrees of freedom.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A weight lineage, benchmark crosswalk, calibration diagnostics and sensitivity table. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
