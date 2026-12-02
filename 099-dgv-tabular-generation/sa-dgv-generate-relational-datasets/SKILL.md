---
name: sa-dgv-generate-relational-datasets
description: "Use when you need to preserve relational structure in synthetic multi-table datasets."
---

# Generate linked synthetic tables

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define entities, primary/foreign keys and relationship cardinalities.
2. Audit the real tables for orphan keys and ambiguous many-to-many semantics.
3. Use the documented multi-table model and metadata definitions on a small linked example.
4. Validate synthetic key integrity, child counts and entity-level aggregates.
5. Compare relationship-sensitive utility on independent real entities rather than only flattened-row marginals.

## Checks and failure handling

- Flattening can overweight large entities and hide broken relationships; evaluate at the intended inference unit.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A relational generator specification, key/aggregate audits and entity-level quality study. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
