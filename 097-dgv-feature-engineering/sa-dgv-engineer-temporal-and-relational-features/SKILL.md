---
name: sa-dgv-engineer-temporal-and-relational-features
description: "Use when you need to construct as-known-at-time aggregations and linked features."
---

# Engineer temporal and relational features

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare entity keys, event/availability timestamps, prediction times and allowable history windows.
2. Define lagged counts, ratios and relational aggregates with explicit inclusive/exclusive boundaries.
3. Exclude events not yet available at prediction time and preserve tied-time rules.
4. Prevent self-target inclusion and entity leakage in neighborhood or group summaries.
5. Check tiny hand-computed sequences and joins before evaluating the feature family.

## Checks and failure handling

- An old event may be published late; event time alone is insufficient for as-known-at-time features.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A temporal/relational feature specification, hand-checked cases and leakage-aware implementation. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Feature research and lineage record](templates/feature-study.json)
