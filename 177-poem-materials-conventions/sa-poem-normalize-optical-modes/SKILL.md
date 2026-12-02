---
name: sa-poem-normalize-optical-modes
description: "Use when you need to normalize optical modes and ports."
---

# Normalize optical modes and ports

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Identify whether each modal coefficient describes field amplitude, power amplitude or a different normalization.
2. Record mode ordering, direction, reference plane, phase and the treatment of evanescent channels.
3. Use the retained overlap or decomposition definition to connect coefficients to physical observables.
4. Check a through connection, reflection case and modal overlap before composing components.
5. Preserve the port convention when exporting data or comparing a device to its circuit model.

## Checks and failure handling

- The squared magnitude of an arbitrary field coefficient is not automatically a transmitted-power fraction.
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
