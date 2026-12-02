---
name: sa-chem-interpret-mass-spectra
description: "Use when you need to evaluate molecular identification from mass-spectrometric evidence."
---

# Interpret mass spectra

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define acquisition mode, ion/adduct/charge, calibration, retention information and candidate identities.
2. Validate spectra and metadata while preserving processing and library provenance.
3. Compare precursor/isotope/fragment evidence under explicit tolerance and matching assumptions.
4. Assess alternative isomers, contaminants, library coverage and identification-level error control.
5. Report confidence and require appropriate independent standards or orthogonal evidence for strong identity claims.

## Checks and failure handling

- A high spectral similarity score is not proof of a unique molecular identity, especially among isomers or poorly covered libraries.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A mass-spectral identification evidence map and unresolved candidates. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
