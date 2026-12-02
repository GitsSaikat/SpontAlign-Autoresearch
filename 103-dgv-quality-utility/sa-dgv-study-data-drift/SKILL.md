---
name: sa-dgv-study-data-drift
description: "Use when you need to detect and explain changes between data populations or releases."
---

# Study data and representation drift

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define reference/current cohorts with aligned units, times and schemas.
2. Separate data-format changes, covariate shifts, label changes and concept changes as rival explanations.
3. Use documented drift/descriptive metrics and compare practical effect sizes with sample-size sensitivity.
4. Inspect conditional and subgroup changes plus downstream calibration or error.
5. Design a discriminating new observation and update the data-use contract when meaning changes.

## Checks and failure handling

- Drift detection does not by itself identify its cause or quantify model harm.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A drift profile, competing-cause assessment and task-specific impact study. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
