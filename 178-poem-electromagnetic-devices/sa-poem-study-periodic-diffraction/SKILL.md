---
name: sa-poem-study-periodic-diffraction
description: "Use when you need to study periodic diffraction and metasurfaces."
---

# Study periodic diffraction and metasurfaces

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define periodic geometry, illumination and the diffraction orders needed to test the hypothesis.
2. Specify material dispersion, polarization, lattice conventions and the retained RCWA formulation.
3. Compute a simple interface or unpatterned-layer reference before patterned structures.
4. Increase Fourier orders and inspect conservation and convergence of each relevant observable.
5. Confirm the feature across independent angles, wavelengths or pattern parameters.

## Checks and failure handling

- Convergence of one diffraction order is not evidence that all outgoing power or near fields have converged.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A device calculation and validation record with the relevant numerical convergence and observable definitions. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
