---
name: sa-dgv-design-tabular-schemas
description: "Use when you need to make table types and scientific semantics explicit."
---

# Design tabular schemas and codebooks

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Write a column inventory with unit, measurement role, domain and missingness semantics.
2. Specify keys, nullability, categorical levels, numeric precision and nested structures.
3. Express supported type and value checks with Pandera or Arrow plus a human-readable codebook.
4. Record schema versions and define compatible versus meaning-changing revisions.
5. Check tiny valid/invalid examples and preserve the exact observed failures.

## Checks and failure handling

- A dtype is a representation choice; retain scientific units and category meanings alongside it.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A versioned machine-readable schema, codebook and representative validation cases. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Formatting and round-trip contract](templates/format-contract.json)
