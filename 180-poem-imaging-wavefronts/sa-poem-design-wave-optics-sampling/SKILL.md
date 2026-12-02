---
name: sa-poem-design-wave-optics-sampling
description: "Use when you need to design wave-optics sampling and propagation."
---

# Design wave-optics sampling and propagation

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the spatial bandwidth, field extent and propagation regime required by the optical question.
2. Relate input/output sampling and transform conventions to the retained propagation method.
3. Test a simple aperture or beam with a known qualitative or analytical reference.
4. Refine spacing, extent and padding separately and inspect aliasing or off-axis effects.
5. Compare the stable observable across a second applicable propagation formulation.

## Checks and failure handling

- A visually smooth diffraction pattern can still be aliased or incorrectly scaled.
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
