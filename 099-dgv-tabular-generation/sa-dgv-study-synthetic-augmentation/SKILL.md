---
name: sa-dgv-study-synthetic-augmentation
description: "Use when you need to test whether synthetic augmentation improves learning on real target populations."
---

# Study synthetic augmentation and rare groups

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the real deployment target, rare groups and primary loss before generating data.
2. Fit generators only to each training fold and keep real validation/test cohorts untouched.
3. Compare real-only, resampling and real-plus-synthetic baselines under matched budgets.
4. Vary synthetic ratio, conditioning and generator seeds while preserving natural test prevalence.
5. Assess calibration, rare-group error and paired real-test gains with uncertainty across independent units.

## Checks and failure handling

- Improvement on synthetic test data does not establish real-population benefit; oversampling changes training prevalence and may require calibration.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

An augmentation study, ratio/seed ledger and protected real-data performance comparison. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
