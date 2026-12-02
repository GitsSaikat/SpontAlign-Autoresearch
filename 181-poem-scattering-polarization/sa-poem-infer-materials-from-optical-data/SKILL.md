---
name: sa-poem-infer-materials-from-optical-data
description: "Use when you need to infer material parameters from optical data."
---

# Infer material parameters from optical data

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define target material/geometry parameters, nuisance terms and the actual measurement uncertainty.
2. Construct a documented ellipsometric or scattering forward model with explicit conventions.
3. Fit a bounded development set and check recovery on a small synthetic reference.
4. Compare alternative parameterizations and inspect correlations or structural residuals.
5. Evaluate independent observables and preserve non-identifiable parameter combinations.

## Checks and failure handling

- Do not report optimizer precision as physical uncertainty or identify a material solely from one good spectral fit.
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
