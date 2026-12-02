---
name: sa-poem-study-anisotropic-optical-stacks
description: "Use when you need to study anisotropic and birefringent stacks."
---

# Study anisotropic and birefringent stacks

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the orientation-dependent optical effect and a matched isotropic reference.
2. Specify dielectric tensors, director fields and Jones/Berreman conventions from the retained definitions.
3. Verify a simple retarder or interface case with explicit incident polarization.
4. Test orientation, discretization and layer-boundary changes separately.
5. Confirm the predicted polarization/intensity behavior on independent angles or wavelengths.

## Checks and failure handling

- Rotating a tensor, rotating coordinates and rotating an optical component must be represented consistently.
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
