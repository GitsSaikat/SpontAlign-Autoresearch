---
name: sa-dgv-design-generation-benchmarks
description: "Use when you need to compare generators without favorable evaluation selection."
---

# Design fair generation benchmarks

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define use cases, datasets, independent units and primary fidelity/utility/privacy targets.
2. Freeze real-data splits before fitting any generator or learned preprocessing.
3. Choose comparable model budgets, sample sizes and hyperparameter-search allowances.
4. Repeat fits and samples with recorded seeds; preserve generator randomness separately from sampling and task-model uncertainty.
5. Select on development evidence and reserve an untouched real cohort for final confirmation.

## Checks and failure handling

- Synthetic rows from one fitted generator are dependent on that fit; increasing row count does not create new independent generator replications.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A benchmark protocol, split manifest, budget table and complete candidate ledger. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Task-specific operational record](templates/benchmark-plan.json)
