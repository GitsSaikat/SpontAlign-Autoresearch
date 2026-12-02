---
name: sa-poem-audit-units-and-phasors
description: "Use when you need to audit electromagnetic units and phasors."
---

# Audit electromagnetic units and phasors

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Recover each solver convention for length, wavelength, frequency and field amplitude.
2. State the harmonic-time sign, complex-index sign and orientation used by every interface.
3. Derive explicit conversions for the quantities entering the scientific claim and record their provenance.
4. Verify conversions on a vacuum wave, a simple interface or a documented reference before mixing solvers.
5. Carry the convention record into all exported fields, powers and fitted parameters.

## Checks and failure handling

- Do not transfer nonlinear coefficients, imaginary refractive indices or angular frequency values by name alone.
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
