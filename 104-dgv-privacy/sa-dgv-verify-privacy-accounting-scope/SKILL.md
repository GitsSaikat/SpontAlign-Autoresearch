---
name: sa-dgv-verify-privacy-accounting-scope
description: "Use when you need to audit whether a privacy claim covers the actual data workflow."
---

# Verify privacy accounting and release scope

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Enumerate source access, preprocessing, fitting, tuning, selection and released artifacts.
2. Map each operation to the stated privacy unit and neighboring relation.
3. Reconcile repeated runs, cached outputs and releases with the documented accountant/composition rules.
4. Separate formal mechanism evidence from empirical attack tests and residual data handling risks.
5. Freeze the verified release scope and preserve the exact settings and accounting records.

## Checks and failure handling

- A private final training step does not retroactively privatize unaccounted data-dependent model selection or published intermediate outputs.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A privacy-operation ledger, composition reconciliation and precisely scoped claim record. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Task-specific operational record](templates/privacy-ledger.json)
