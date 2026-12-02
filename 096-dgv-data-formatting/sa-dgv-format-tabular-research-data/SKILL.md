---
name: sa-dgv-format-tabular-research-data
description: "Use when you need to convert raw tables into an analysis-ready representation while preserving meaning."
---

# Format tabular research data

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define row grain, identifiers, column meanings, units and allowed missing codes before conversion.
2. Parse numerics, categories, booleans and dates with explicit locale, precision and timezone rules.
3. Preserve identifiers as strings when leading zeros or large integer values carry meaning.
4. Separate structural missingness, unknown and observed zeros; record every coercion and rejected record.
5. Round-trip a small export and compare values, types, row counts, keys and category semantics before publishing the formatted table.

## Checks and failure handling

- Automatic inference can change identifiers, monetary precision or missing values; preserve raw inputs and reversible mappings.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A formatted table, schema, codebook, conversion log and round-trip evidence. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Formatting and round-trip contract](templates/format-contract.json)
