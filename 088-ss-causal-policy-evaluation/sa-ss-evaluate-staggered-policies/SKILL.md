---
name: sa-ss-evaluate-staggered-policies
description: "Use when you need to estimate dynamic policy effects with explicit comparison cohorts."
---

# Evaluate staggered policy adoption

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Build cohort, period and adoption indicators; verify once-treated-always-treated for the selected did estimator.
2. Declare never-treated or not-yet-treated controls, anticipation windows and conditional parallel-trend assumptions.
3. Estimate group-time effects with documented did operations and preserve cohort support.
4. Aggregate only with stated weights and horizons; report event-time estimates with simultaneous inference where appropriate.
5. Use available sensitivity methods on compatible event-study estimates and covariance, recording the mapping and assumptions.

## Checks and failure handling

- A non-significant pretrend test does not establish parallel trends; do not silently apply an absorbing-treatment estimator to policy reversals.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A cohort-support audit, group-time estimates, aggregation weights and sensitivity results. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
