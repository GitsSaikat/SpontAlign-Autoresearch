---
name: sa-poem-extract-mode-area-dispersion
description: "Use when you need to extract mode area and waveguide dispersion."
---

# Extract mode area and waveguide dispersion

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the effective-area or dispersion quantity and its physical use in the study.
2. Match field normalization, frequency/wavelength coordinates and material dispersion conventions.
3. Evaluate the documented mode-area or dispersion workflow with converged mesh and mode identity.
4. Check wavelength-step sensitivity and mode tracking near crossings before taking numerical derivatives.
5. Compare a reference case and propagate the extraction uncertainty into nonlinear or circuit predictions.

## Checks and failure handling

- Different effective-area definitions and derivative conventions can support different observables; retain the exact definition used.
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
