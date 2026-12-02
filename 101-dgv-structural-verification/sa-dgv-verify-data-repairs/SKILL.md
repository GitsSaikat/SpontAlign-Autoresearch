---
name: sa-dgv-verify-data-repairs
description: "Use when you need to repair data defects without hiding changes to the scientific sample."
---

# Verify and evaluate data repairs

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Classify failures as parse errors, missingness, inconsistent records, suspected labels or legitimate rare cases.
2. Choose deterministic corrections only when the source or contract identifies the intended value.
3. Preserve raw values, proposed replacements, reasons and uncertainty.
4. Compare analysis and subgroup composition before and after each repair policy.
5. Freeze the selected repair rule on development data and retain unresolved observations for appropriate sensitivity analysis.

## Checks and failure handling

- A model suggestion is evidence for review rather than ground truth; avoid deleting difficult minority cases merely to improve quality metrics.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A reversible repair ledger, cohort-change audit and downstream sensitivity comparison. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
