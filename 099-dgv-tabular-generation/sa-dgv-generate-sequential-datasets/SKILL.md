---
name: sa-dgv-generate-sequential-datasets
description: "Use when you need to synthesize sequences while preserving declared temporal structure."
---

# Generate sequential research datasets

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare sequence identity, time ordering, contexts, outcomes and permitted length distributions.
2. Partition real data by independent entities/time before fitting.
3. Inspect documented sequential generator definitions and run a tiny representative sequence.
4. Evaluate lengths, transitions, lags, rare events and prediction-time availability.
5. Test downstream forecasting on a protected real future/entity cohort and compare simple temporal baselines.

## Checks and failure handling

- Random row similarity can conceal incorrect dynamics; count sequences and generator fits separately from timesteps.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A sequence-generation contract, temporal diagnostics and real-held-out utility study. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
