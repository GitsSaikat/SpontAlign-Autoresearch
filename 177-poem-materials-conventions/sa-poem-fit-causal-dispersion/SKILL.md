---
name: sa-poem-fit-causal-dispersion
description: "Use when you need to fit and challenge optical dispersion models."
---

# Fit and challenge optical dispersion models

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the spectral data, uncertainty and observables a dispersion fit must support.
2. Choose the documented constitutive parameterization and physical constraints for the material regime.
3. Fit only within development data with explicit units, bounds and initialization.
4. Inspect residual structure, parameter tradeoffs and applicable passivity or asymptotic checks.
5. Evaluate independent spectral conditions and compare simpler parameterizations before selecting a model.

## Checks and failure handling

- A good spectral fit does not by itself establish causality, passivity, extrapolation accuracy or unique parameters.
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
