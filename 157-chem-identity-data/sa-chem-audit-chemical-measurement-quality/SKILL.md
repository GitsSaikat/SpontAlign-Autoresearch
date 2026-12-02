---
name: sa-chem-audit-chemical-measurement-quality
description: "Use when you need to separate chemical signal from calibration and preparation artifacts."
---

# Audit chemical measurement quality

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define analyte, measurand, calibration range, independent preparations and relevant controls.
2. Inspect blanks, standards, drift, contamination, recovery, saturation and detection/censoring.
3. Test observation-model residuals and whether nuisance changes coincide with the chemical condition.
4. Quantify supported repeatability and systematic contributions with covariance and preparation hierarchy preserved.
5. Report the supported signal and one control or orthogonal measurement needed to resolve ambiguity.

## Checks and failure handling

- A precise fit or repeated injection does not establish calibration validity, sample identity or independent chemical replication.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A measurement-validity audit and uncertainty/control plan. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
