---
name: sa-poem-characterize-optical-spectrum-measurements
description: "Use when you need to characterize optical spectrum measurements."
---

# Characterize optical spectrum measurements

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the spectral feature and the measurement precision needed to test it.
2. Match the documented analyzer model and settings to resolution, sampling and signal units.
3. Verify acquisition and metadata on a known or calibration reference within the approved envelope.
4. Vary applicable settings to separate instrument response and repeatability from source physics.
5. Compare independent measurements and retain uncertainty and raw spectra for the claimed feature.

## Checks and failure handling

- A displayed narrow peak does not establish intrinsic linewidth without accounting for the instrument response and measurement conditions.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

An acquisition or analysis record with raw-data identities, calibration, device settings and actual checks. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
