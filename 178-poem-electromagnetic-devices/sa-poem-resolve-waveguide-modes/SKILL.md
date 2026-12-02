---
name: sa-poem-resolve-waveguide-modes
description: "Use when you need to resolve waveguide eigenmodes."
---

# Resolve waveguide eigenmodes

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. State the waveguide geometry, symmetry, frequency and modes relevant to the hypothesis.
2. Choose the retained eigenmode formulation with explicit materials, boundaries and field normalization.
3. Resolve modes on a small mesh and track identities through parameter changes.
4. Challenge mesh size, domain extent and boundary choices while monitoring effective index and field confinement.
5. Confirm the conclusion on independent geometry or with a second applicable mode workflow.

## Checks and failure handling

- Mode ordering can change at crossings; a changed eigenvalue index does not prove a new physical branch.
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
