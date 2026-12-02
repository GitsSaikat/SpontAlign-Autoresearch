---
name: sa-poem-curate-optical-constants
description: "Use when you need to curate optical material constants."
---

# Curate optical material constants

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define material composition, sample condition, wavelength range and temperature relevant to the hypothesis.
2. Read the retained material record and its original literature attribution before selecting an optical model.
3. Preserve tabulated units, formula domains and complex-index conventions; document interpolation and transformations.
4. Compare overlapping data or simple expected limits without extrapolating outside the stated regime silently.
5. Propagate plausible material variation through the claimed observable and preserve record hashes.

## Checks and failure handling

- Different samples and measurement conditions are scientific alternatives, not interchangeable entries in a material catalog.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A versioned convention, material or extraction record with traceable definitions and verified conversions. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
