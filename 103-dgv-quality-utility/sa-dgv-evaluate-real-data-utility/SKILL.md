---
name: sa-dgv-evaluate-real-data-utility
description: "Use when you need to test whether synthetic data supports a specified real-data task."
---

# Evaluate synthetic-data utility on real data

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze independent real fit, selection and final test cohorts before generator training.
2. Define train-on-synthetic/test-on-real and real-only comparators with matched task-model selection budgets.
3. Fit transformations and generators within the proper training partitions.
4. Evaluate the frozen pipeline on real test units with calibration, subgroup performance and uncertainty.
5. Distinguish utility for the chosen task from fidelity and privacy claims.

## Checks and failure handling

- If synthetic generation sees the final real test records, TSTR is contaminated even when the task model trains only on synthetic rows.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A task-specific utility benchmark, split lineage and protected real-test comparison. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Task-specific operational record](templates/utility-protocol.json)
