---
name: sa-poem-audit-photonic-state-truncation
description: "Use when you need to audit photonic state truncation and probabilities."
---

# Audit photonic state truncation and probabilities

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Identify which state representation and basis cutoff support the scientific claim.
2. Record photon-number, tensor ordering and probability normalization conventions.
3. Verify a small known state and compare documented representations where their assumptions overlap.
4. Increase truncation and solver precision while tracking normalization and the target observable.
5. Retain conclusions stable under those checks and report any unaccounted probability mass.

## Checks and failure handling

- Renormalizing a truncated distribution can hide lost mass and change the interpretation of a claimed probability.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A quantum-optical calculation with state conventions, convergence checks and appropriately scoped conclusions. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
