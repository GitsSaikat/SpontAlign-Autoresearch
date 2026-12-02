---
name: sa-poem-validate-particle-scattering
description: "Use when you need to validate particle-scattering predictions."
---

# Validate particle-scattering predictions

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define particle geometry, material response and the measured scattering quantity.
2. Match size parameter, index sign, incident normalization and angular conventions.
3. Use the documented sphere reference and check relevant boundary or backscattering quantities.
4. Compare resolved near/far-field observables and numerical settings in a controlled regime.
5. Evaluate independent sizes or wavelengths before interpreting a scattering feature.

## Checks and failure handling

- Scattering efficiency, cross-section, angular intensity and detector-collected power are distinct observables.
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
