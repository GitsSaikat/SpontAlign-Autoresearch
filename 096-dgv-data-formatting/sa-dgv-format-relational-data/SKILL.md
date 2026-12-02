---
name: sa-dgv-format-relational-data
description: "Use when you need to preserve keys, entities and cardinality across linked datasets."
---

# Format linked and relational research tables

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify tables, row grain, primary keys and foreign-key relationships.
2. Declare one-to-one, one-to-many and many-to-many joins and their scientific denominators.
3. Audit key uniqueness, orphan records, join multiplication and null key behavior.
4. Export linked tables with schema and relationship metadata, retaining source identities.
5. Reconcile entity and aggregate counts before and after conversion using independent small examples.

## Checks and failure handling

- A successful SQL join may silently multiply observations; validate cardinality against the intended unit.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A relational schema, key/relationship audit and denominator-preserving exports. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Formatting and round-trip contract](templates/format-contract.json)
