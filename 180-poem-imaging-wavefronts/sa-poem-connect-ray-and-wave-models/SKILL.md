---
name: sa-poem-connect-ray-and-wave-models
description: "Use when you need to connect ray and wave optical models."
---

# Connect ray and wave optical models

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. State the system observable and the ray-to-wave approximation under examination.
2. Recover coordinate frames, optical path, ray weights and polarization definitions.
3. Transfer documented ray results to the retained physical-optics representation in a simple reference system.
4. Check pupil sampling, field reconstruction and phase conventions against a compatible wave reference.
5. Confirm system-level conclusions on independent field points or wavelengths.

## Checks and failure handling

- A geometric spot diagram cannot by itself establish diffraction-limited image formation.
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
