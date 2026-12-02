---
name: sa-dgv-define-disclosure-threat-models
description: "Use when you need to specify what information a synthetic-data adversary could recover."
---

# Define synthetic-data disclosure threat models

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define protected units, sensitive attributes, auxiliary knowledge and release access.
2. Separate singling-out, linking, attribute inference and training-membership concerns.
3. Specify independent controls and realistic attack success baselines.
4. Identify direct identifiers and record linkages that need assessment.
5. Freeze the attack scenarios and acceptable evidence before generator selection.

## Checks and failure handling

- Protecting rows differs from protecting people with multiple rows; declare the privacy unit explicitly.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A threat model, protected-unit map and attack/evaluation protocol. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
