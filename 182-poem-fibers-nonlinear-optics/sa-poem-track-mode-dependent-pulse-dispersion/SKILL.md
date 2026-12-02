---
name: sa-poem-track-mode-dependent-pulse-dispersion
description: "Use when you need to track mode-dependent pulse dispersion."
---

# Track mode-dependent pulse dispersion

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Identify which waveguide-mode quantity affects the pulse prediction.
2. Extract or read documented dispersion and mode-profile data with explicit wavelength/frequency definitions.
3. Connect the mode data to the retained propagation model without changing normalization conventions.
4. Check mode tracking and derivative/interpolation sensitivity around avoided crossings or rapid dispersion.
5. Propagate the extraction uncertainty into independently evaluated pulse observables.

## Checks and failure handling

- Do not insert a mode-area or dispersion curve outside its characterized mode and spectral domain.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A pulse, amplifier or optical-link study with explicit model terms, numerical controls and independent conditions. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
