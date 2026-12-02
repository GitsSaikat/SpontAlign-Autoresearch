---
name: sa-dgv-audit-synthetic-disclosure
description: "Use when you need to evaluate synthetic-data disclosure using explicit attacks and controls."
---

# Audit disclosure risk in synthetic tables

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze original training, synthetic release and independent real control datasets at the protected-unit level.
2. Configure documented singling-out, linkability or inference attacks to match the threat model.
3. Evaluate attack and baseline/control success with supported confidence intervals.
4. Repeat across relevant attributes, subgroups and synthetic samples while preserving the declared attack family.
5. Report the empirical attack scope and prioritize generation changes that reduce demonstrated risk.

## Checks and failure handling

- Low success for tested attacks is empirical evidence about those attacks; keep it separate from formal differential-privacy guarantees.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

An attack configuration, control/baseline results and uncertainty-aware disclosure assessment. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
