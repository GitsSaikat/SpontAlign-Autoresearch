---
name: sa-dgv-calibrate-analysis-metrics
description: "Use when you need to verify that evaluation scores measure the intended research target."
---

# Calibrate analysis and evaluation metrics

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define each metric target, required inputs, scale, direction and aggregation unit.
2. Inspect documented metric/evaluator definitions and fixed configurations.
3. Check known-good, known-bad and ambiguous cases against independent references.
4. Measure evaluator bias, sampling error and disagreement across source/language/task slices.
5. Freeze metric selection on development material and preserve every score family used for confirmation.

## Checks and failure handling

- Agreement with another automated evaluator is not a substitute for independent reference validity.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A metric specification, known-answer checks and calibrated evaluator error report. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
