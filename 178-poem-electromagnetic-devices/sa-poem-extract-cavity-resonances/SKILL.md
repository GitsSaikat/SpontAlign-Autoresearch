---
name: sa-poem-extract-cavity-resonances
description: "Use when you need to extract cavity resonances and decay."
---

# Extract cavity resonances and decay

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the resonance frequency, decay or line-shape quantity and the physical mechanism being tested.
2. Separate source spectrum, coupling geometry and monitor response from the resonant system.
3. Use the retained cavity workflow to gather time or spectral observations with an adequate run window.
4. Vary source, monitor and numerical settings to distinguish a cavity feature from excitation or fitting artifacts.
5. Compare independent extraction conditions and preserve uncertainty in frequency, linewidth and coupling.

## Checks and failure handling

- A finite simulation window or an excitation artifact can mimic a narrow resonance; do not infer a lifetime from a plot alone.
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
