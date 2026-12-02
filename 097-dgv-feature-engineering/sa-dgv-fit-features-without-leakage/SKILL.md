---
name: sa-dgv-fit-features-without-leakage
description: "Use when you need to prevent evaluation information from entering learned features."
---

# Fit and audit features without leakage

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map every input and fitted artifact to its person/entity/source/time lineage.
2. Define the prediction target and assign independent evaluation units before preprocessing.
3. Audit imputation, encoding, vocabulary learning, selection, target encoding and representation tuning inside each fold.
4. For target-derived features, use nested out-of-fold construction so a row never sees its own target through fitted aggregates.
5. Verify availability timestamps and protected split isolation using the bundled contract checker, then inspect actual transformation execution.

## Checks and failure handling

- The checker audits declared feature lineage; verify declarations against code and logs, including target encoders and cached fitted artifacts.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A feature lineage graph, split/availability audit and corrected fold-local pipeline. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Feature research and lineage record](templates/feature-study.json)
- [Declared feature-contract checker](scripts/check_feature_contract.py): run `python scripts/check_feature_contract.py templates/feature-contract-example.json` from this bundle.
- [Feature-contract example](templates/feature-contract-example.json)
