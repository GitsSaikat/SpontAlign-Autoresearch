---
name: sa-poem-interpret-psf-and-transfer-functions
description: "Use when you need to interpret PSFs and optical transfer functions."
---

# Interpret PSFs and optical transfer functions

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the imaging decision, pupil, wavelength distribution and coherence assumptions.
2. Build the documented propagation chain with explicit detector sampling and normalization.
3. Verify an unaberrated reference before introducing the proposed optical effect.
4. Compare PSF and transfer-function changes while controlling field of view and sampling.
5. Confirm the interpretation across independent wavelengths, aberrations or detector conditions.

## Checks and failure handling

- Peak intensity, encircled energy and transfer response answer different questions; do not exchange them as a single image-quality score.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

An imaging or propagation analysis with explicit sampling, normalization and independently checked observables. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
