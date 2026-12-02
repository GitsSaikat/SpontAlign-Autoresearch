---
name: sa-poem-study-beam-shaping-controls
description: "Use when you need to study beam shaping with controlled references."
---

# Study beam shaping with controlled references

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the desired beam observable and a simpler aperture or phase-mask baseline.
2. Select documented sources, masks and propagation operators with explicit units and power normalization.
3. Reproduce the smallest known-answer beam before adding shaping elements.
4. Change one aperture, phase or alignment mechanism at a time and inspect intensity plus phase.
5. Confirm the claimed shaping behavior on held-out distances, wavelengths or input perturbations.

## Checks and failure handling

- Do not infer a new propagation mechanism from an intensity image without controls for phase, aperture and sampling.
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
