---
name: sa-dgv-design-scientific-features
description: "Use when you need to create features tied to hypotheses, measurement and decision timing."
---

# Design scientifically motivated features

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the target, prediction/measurement time, observational unit and scientific mechanism.
2. Propose features with clear meanings, sources, units and expected relationships to outcomes.
3. Document availability times and whether each transformation is fixed or learned.
4. Compare simple feature baselines and mechanism-based alternatives under the same partitions.
5. Retain only choices supported by development evidence and confirm the frozen set on independent units.

## Checks and failure handling

- A useful predictor can be a proxy or leakage artifact; keep predictive contribution separate from causal interpretation.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A feature hypothesis ledger, provenance/availability contract and fair ablation plan. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Feature research and lineage record](templates/feature-study.json)
