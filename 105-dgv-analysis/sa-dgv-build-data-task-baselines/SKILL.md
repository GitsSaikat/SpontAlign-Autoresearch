---
name: sa-dgv-build-data-task-baselines
description: "Use when you need to measure predictive information in text and tabular datasets fairly."
---

# Build reproducible predictive baselines

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the task, real target population, decision loss and information available at prediction time.
2. Freeze entity/source/time-aware partitions and simple dummy/linear baselines.
3. Fit preprocessing and tuning within training folds using matched budgets.
4. Evaluate calibration, discrimination/regression error and subgroup behavior on protected real data.
5. Compare synthetic, curated and original-training variants with paired uncertainty and complete outcomes.

## Checks and failure handling

- Prediction gains do not identify causal mechanisms; retain that distinction in the resulting scientific claim.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A baseline benchmark, fitted pipeline identities and independently evaluated task comparison. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
