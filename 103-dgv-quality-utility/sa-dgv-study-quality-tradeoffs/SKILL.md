---
name: sa-dgv-study-quality-tradeoffs
description: "Use when you need to compare data-generation choices across distinct scientific objectives."
---

# Study fidelity, utility, diversity and privacy tradeoffs

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define separate objective metrics and acceptable ranges for the intended use.
2. Evaluate each generator/filter configuration on fixed independent references.
3. Repeat fitting and sampling with matched budgets and record failed configurations.
4. Construct tradeoff comparisons without selecting a universal composite score after seeing outcomes.
5. Choose a development candidate using explicit decision weights and confirm the selected configuration independently.

## Checks and failure handling

- An empirical privacy score, downstream task score and distribution score carry different evidence meanings; retain them separately.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A multi-objective candidate ledger, uncertainty-aware tradeoff analysis and frozen selection rule. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
