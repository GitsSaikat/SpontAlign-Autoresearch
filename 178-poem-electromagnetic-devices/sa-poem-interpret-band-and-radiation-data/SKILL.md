---
name: sa-poem-interpret-band-and-radiation-data
description: "Use when you need to interpret photonic bands and radiation data."
---

# Interpret photonic bands and radiation data

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the band, gap or radiative feature and the relevant symmetry and wavevector path.
2. Run the retained MPB tutorial or inspect already computed data through the documented mode-result properties.
3. Preserve real/imaginary frequency definitions, reciprocal vectors and mode identities when processing outputs.
4. Refine basis and wavevector sampling and inspect fields around suspected crossings or gaps.
5. Test the physical interpretation against independent parameter changes and a compatible numerical method.

## Checks and failure handling

- A gap on a selected path need not be a complete gap; properties of stored guided-mode results do not define an entire solver setup.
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
