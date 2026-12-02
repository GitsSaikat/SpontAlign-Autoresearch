---
name: sa-dgv-generate-constrained-tables
description: "Use when you need to produce synthetic tables with explicit scientific constraints."
---

# Generate constrained and conditional tables

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify allowed values, cross-field rules and conditional sampling targets.
2. Map documented transformations and supported constraint definitions to those rules.
3. Generate small conditional samples and check rare or infeasible conditions.
4. Record rejection, repair and sampling rates by condition and subgroup.
5. Evaluate the accepted distribution and downstream consequences after constraints are applied.

## Checks and failure handling

- Rejection and repair can change the target distribution; include them in the generation mechanism and evaluation.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A constrained generation recipe, feasibility tests and post-filter quality assessment. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
