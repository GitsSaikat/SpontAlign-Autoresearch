---
name: sa-poem-align-polarization-conventions
description: "Use when you need to align polarization and coordinate conventions."
---

# Align polarization and coordinate conventions

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define propagation directions, coordinate handedness and the polarization observables being compared.
2. Record Jones, Stokes and Mueller orderings, phase and normalization conventions from the selected definitions.
3. Derive basis changes rather than comparing matrix entries from different frames directly.
4. Verify identity, polarizer and retarder cases with known input states before complex systems.
5. Preserve transformed bases and compare measurable intensities or polarization states across independent conditions.

## Checks and failure handling

- Jones descriptions require their coherence assumptions; a Mueller matrix cannot generally be replaced by an arbitrary Jones matrix.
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
