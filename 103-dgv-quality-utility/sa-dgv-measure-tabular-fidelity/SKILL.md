---
name: sa-dgv-measure-tabular-fidelity
description: "Use when you need to compare synthetic and real distributions at scientifically relevant levels."
---

# Measure tabular distribution fidelity

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the real reference population and the marginal, joint, conditional and tail properties needed for use.
2. Choose documented metrics with explicit direction, scale and sampling behavior.
3. Compare against real-versus-real baselines to characterize finite-sample variation.
4. Evaluate rare categories, subgroup relationships and missingness rather than only averages.
5. Report multiple relevant discrepancies and their uncertainty without collapsing distinct failures into one favorable score.

## Checks and failure handling

- A failure to reject a two-sample null does not establish equivalence; prespecify meaningful tolerances and examine test power.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A fidelity profile, real-data baselines and scientifically scoped discrepancy report. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
