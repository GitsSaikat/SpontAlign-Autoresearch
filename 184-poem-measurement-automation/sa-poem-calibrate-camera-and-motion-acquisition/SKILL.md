---
name: sa-poem-calibrate-camera-and-motion-acquisition
description: "Use when you need to calibrate camera and motion acquisition."
---

# Calibrate camera and motion acquisition

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the image or position observable and its calibration requirements.
2. Identify the documented device/SDK, frame format, coordinates and authorized motion range.
3. Verify a mock or approved reference acquisition with explicit exposure, gain and position metadata.
4. Inspect dropped frames, buffer ownership, saturation, timing and repeatability before a scientific sweep.
5. Preserve raw frames and calibration versions and confirm the result on independent acquisitions.

## Checks and failure handling

- Pixel values and stage commands are not automatically calibrated optical intensity and physical position.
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
