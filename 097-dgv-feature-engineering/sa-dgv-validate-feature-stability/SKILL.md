---
name: sa-dgv-validate-feature-stability
description: "Use when you need to test whether engineered features retain their meaning under change."
---

# Validate feature meaning and stability

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define expected invariances and plausible domain, temporal and source shifts.
2. Perturb units, category ordering, text formatting and missingness without changing intended meaning.
3. Measure feature-output and downstream changes under each perturbation.
4. Track subgroup support and identify features whose meaning changes across settings.
5. Revise unstable transformations and confirm the revised feature contract on fresh cases.

## Checks and failure handling

- A stable aggregate distribution can hide a changed conditional relationship or reversed subgroup behavior.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A feature stability matrix, minimized failures and a revised representation contract. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Feature research and lineage record](templates/feature-study.json)
