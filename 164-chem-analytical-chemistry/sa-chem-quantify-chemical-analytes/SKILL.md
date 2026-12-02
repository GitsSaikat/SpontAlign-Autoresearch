---
name: sa-chem-quantify-chemical-analytes
description: "Use when you need to estimate chemical abundance with valid calibration and uncertainty."
---

# Quantify chemical analytes

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define analyte, matrix, preparation units, calibration standards and the concentration/amount target.
2. Inspect response linearity, recovery, matrix effects, internal standards and detection/censoring.
3. Fit an appropriate calibration/observation model with uncertainty and replicate hierarchy preserved.
4. Challenge drift, range, interference and preprocessing assumptions using supplied controls.
5. Report quantities, uncertainty and supported ranges rather than extrapolated precision.

## Checks and failure handling

- Repeated injections do not measure preparation variability; a calibration curve can be precise and biased by matrix effects.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A calibration/quantification report with traceable uncertainty. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
