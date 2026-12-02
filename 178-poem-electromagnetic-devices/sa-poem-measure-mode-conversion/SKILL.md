---
name: sa-poem-measure-mode-conversion
description: "Use when you need to measure optical mode conversion."
---

# Measure optical mode conversion

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Specify input and output modes, directions and the conversion observable.
2. Match source modes and monitor decomposition to a documented power convention.
3. Measure conversion, reflection and other resolved channels in a simple reference device first.
4. Challenge port placement, basis truncation, mesh and unintended mode excitation.
5. Confirm mode-selective behavior across held-out frequencies or geometries and report unresolved channels.

## Checks and failure handling

- A favorable target-mode coefficient can coexist with reflection, radiation or power in unmeasured modes.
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
