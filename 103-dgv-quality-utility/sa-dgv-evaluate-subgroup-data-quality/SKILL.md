---
name: sa-dgv-evaluate-subgroup-data-quality
description: "Use when you need to test whether aggregate quality hides harmful or scientifically important subgroup errors."
---

# Evaluate subgroup and conditional data quality

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define meaningful groups, intersections and conditional targets before comparing results.
2. Measure support, missingness, relationships, calibration and error within each supported slice.
3. Report counts and uncertainty, with a plan for sparse groups and multiple comparisons.
4. Compare aggregate and subgroup rankings across generator/curation candidates.
5. Investigate explanatory cases and confirm selected subgroup findings on independent real units.

## Checks and failure handling

- Balanced synthetic row counts do not establish fair outcomes or faithful conditional relationships.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A supported-slice quality report, aggregate/subgroup discrepancy analysis and confirmation plan. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
