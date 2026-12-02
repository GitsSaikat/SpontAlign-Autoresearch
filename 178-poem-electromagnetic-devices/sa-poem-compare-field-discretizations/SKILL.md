---
name: sa-poem-compare-field-discretizations
description: "Use when you need to compare electromagnetic field discretizations."
---

# Compare electromagnetic field discretizations

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Choose a device observable that time-domain and frequency-domain calculations should share.
2. Align geometry, material response, illumination and observable definitions before comparing methods.
3. Use the retained FDFD notebook and a compatible documented FDTD reference with separate numerical controls.
4. Converge each method independently and examine discrepancies in interfaces, source normalization and frequency sampling.
5. Confirm shared predictions only in the physical regime both formulations represent.

## Checks and failure handling

- Numerical agreement at one coarse resolution can result from shared biases; compare independently converged quantities.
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
