---
name: sa-dgv-design-private-generation-training
description: "Use when you need to train supported generative models under a declared differential-privacy accounting model."
---

# Design differentially private generator training

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare neighboring datasets, protected unit, clipping unit, sample mechanism and epsilon/delta target.
2. Select a documented compatible model and inspect gradient/accountant behavior on a small case.
3. Keep data-dependent preprocessing, tuning and repeated training inside the stated privacy accounting scope.
4. Track sampling, clipping, noise and composition across every release-relevant run.
5. Evaluate downstream utility separately and record the complete privacy mechanism and accounting evidence.

## Checks and failure handling

- Record-level DP-SGD does not automatically provide person-level protection for repeated records; define contribution bounds and the corresponding valid mechanism.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A privacy mechanism specification, compatible training plan, accounting trace and utility study. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
