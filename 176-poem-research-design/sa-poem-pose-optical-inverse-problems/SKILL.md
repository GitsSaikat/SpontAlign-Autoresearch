---
name: sa-poem-pose-optical-inverse-problems
description: "Use when you need to pose identifiable optical inverse problems."
---

# Pose identifiable optical inverse problems

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the unknown physical parameters, measured observables and decision-relevant precision.
2. Separate calibration parameters, nuisance effects and constitutive choices from the target quantities.
3. Use the retained fitting definitions to construct a bounded forward model with explicit noise and units.
4. Test parameter tradeoffs, multiple initializations and synthetic recovery before interpreting a fit.
5. Evaluate held-out wavelengths, angles or measurement conditions and retain competing explanations.

## Checks and failure handling

- A low residual or optimizer convergence does not establish parameter identifiability or a unique material model.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A falsifiable study plan or completed study record with explicit competing explanations and decision criteria. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
