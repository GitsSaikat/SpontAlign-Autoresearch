---
name: sa-bio-audit-mass-spectrometry-data
description: "Use when you need to preserve measurement meaning in proteomic and metabolomic inputs."
---

# Audit mass-spectrometry data

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define acquisition mode, instrument/run, biological sample, preparation and intended analyte.
2. Inspect spectra/chromatograms, retention time, mass units, calibration and raw-format metadata.
3. Audit blanks, quality controls, batch, drift and sample/run correspondence before processing.
4. Validate parsing and representative peak properties against supplied known cases.
5. Freeze raw-to-analysis lineage and unresolved acquisition or calibration issues.

## Checks and failure handling

- A parsed mzML file does not establish instrument calibration or biological sample identity.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A mass-spectrometry data contract and quality-control ledger. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
