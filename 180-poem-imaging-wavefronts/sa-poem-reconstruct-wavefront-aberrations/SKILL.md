---
name: sa-poem-reconstruct-wavefront-aberrations
description: "Use when you need to reconstruct and test wavefront aberrations."
---

# Reconstruct and test wavefront aberrations

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the measured or imposed wavefront quantity and its pupil support.
2. Align OPD/phase units, polynomial basis, indexing and coefficient normalization.
3. Fit or construct a small documented aberration case and verify the reconstruction.
4. Inspect residual structure and ambiguity from pupil masking, alignment or basis truncation.
5. Test independent wavefront conditions and propagate uncertainty into imaging predictions.

## Checks and failure handling

- Polynomial coefficients from different conventions or pupils are not directly comparable.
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
