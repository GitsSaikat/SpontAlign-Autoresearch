---
name: sa-poem-reconstruct-photon-counting-images
description: "Use when you need to reconstruct time-resolved photon images."
---

# Reconstruct time-resolved photon images

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the image, time-resolved statistic and independent acquisition units.
2. Map documented photon records to pixels, channels and time bins with explicit metadata.
3. Validate a small known or synthetic image before processing full acquisition records.
4. Check background handling, binning, low-count variability and transformations of the raw events.
5. Evaluate independent data and preserve the distinction between reconstruction, fitted interpretation and measured quantities.

## Checks and failure handling

- A processed lifetime or spatial map can inherit selection and low-count biases that are absent from a display-only image.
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
