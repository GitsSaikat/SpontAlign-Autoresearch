---
name: sa-poem-formulate-pulse-propagation
description: "Use when you need to formulate nonlinear pulse propagation studies."
---

# Formulate nonlinear pulse propagation studies

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the pulse observable, propagation regime and physical responses needed by the question.
2. Match carrier/envelope, frequency grid, energy normalization, dispersion and nonlinear-response conventions.
3. Reproduce the documented minimal pulse model with a simple linear or soliton reference.
4. Refine temporal window, spectral span and propagation settings separately.
5. Confirm the interpretation with independent pulse or medium conditions.

## Checks and failure handling

- A pulse-envelope model does not automatically represent every vector, ionization or broadband effect.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A pulse, amplifier or optical-link study with explicit model terms, numerical controls and independent conditions. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
