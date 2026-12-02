---
name: sa-chem-process-chemical-spectra
description: "Use when you need to preserve quantitative meaning through spectral processing."
---

# Process chemical spectra

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define assay, analyte, acquisition metadata, axes/units and the intended chemical quantity.
2. Preserve raw data and validate calibration, background, normalization and processing order.
3. Inspect resolution, phase/baseline, noise, saturation and missing/censored signals.
4. Test representative complete examples and sensitivity to justified processing choices.
5. Report traceable processed spectra and measurement uncertainty separately from chemical assignments.

## Checks and failure handling

- Display smoothing, baseline correction or normalization can create or erase quantitative spectral differences.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A spectral processing ledger and quality-control audit. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
