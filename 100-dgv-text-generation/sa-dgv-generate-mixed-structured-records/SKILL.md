---
name: sa-dgv-generate-mixed-structured-records
description: "Use when you need to combine sampled fields and generated text under a coherent record schema."
---

# Generate mixed text and tabular records

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define typed columns, dependencies and conditional relationships before generation.
2. Use the supplied sampler parameters and recipe/schema components for documented structured generation paths.
3. Generate factual or fictional text with explicit lineage to sampled inputs.
4. Validate record structure and cross-field consistency separately from factual support.
5. Compare joint coverage and rejection/repair rates across parameter combinations and preserve failed records.

## Checks and failure handling

- Inspect the concrete documented execution entry points before composing new Data Designer APIs; use an independent schema validator for acceptance.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A mixed-record schema, dependency plan, supported generation recipe and consistency evidence. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
