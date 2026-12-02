---
name: sa-dgv-simulate-dependence-and-clusters
description: "Use when you need to study how dependence changes statistical and predictive results."
---

# Simulate correlated and hierarchical observations

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare correlation, cluster structure, repeated observations and the independent sampling unit.
2. Choose valid covariance/dependence parameters and verify them on tiny cases.
3. Generate scenarios spanning weak/strong dependence and unequal cluster sizes.
4. Compare realized relationships and estimator behavior across independent simulation repetitions.
5. Relate discrepancies to model assumptions rather than forcing one favorable simulation setting.

## Checks and failure handling

- Matching marginal distributions does not fix dependence; report the joint structure and number of independent clusters.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A dependence-scenario matrix, generated fixtures and estimator-behavior analysis. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
