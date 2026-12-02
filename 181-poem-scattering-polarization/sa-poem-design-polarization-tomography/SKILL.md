---
name: sa-poem-design-polarization-tomography
description: "Use when you need to design polarization and optical-element tomography."
---

# Design polarization and optical-element tomography

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the state or element parameters and the measurements needed to distinguish them.
2. Choose documented input/analyzer settings and a common Stokes/Mueller convention.
3. Verify identity and simple polarizer/retarder cases before estimating an unknown system.
4. Test measurement redundancy, noise sensitivity and applicable physical consistency checks.
5. Validate the inferred model with independent input polarization states.

## Checks and failure handling

- An incomplete set of intensities need not identify a unique optical state or element model.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A scattering, layered-media or polarization study with regime checks, uncertainty and supported interpretation. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
