---
name: sa-poem-build-parameterized-photonic-layouts
description: "Use when you need to build parameterized photonic layouts."
---

# Build parameterized photonic layouts

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Translate the physical design hypothesis into explicit geometry and technology parameters.
2. Define hierarchy, cross-sections, ports and coordinate units using retained layout examples.
3. Construct the smallest parameterized component and inspect its exported geometry.
4. Check references, transforms and intended dimensions before generating variants.
5. Connect each layout version to its physical model and preserve design provenance.

## Checks and failure handling

- A valid exported mask does not establish manufacturability or agreement with the simulated material cross-section.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A versioned layout, circuit or interface artifact linked to its physical assumptions and verification evidence. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
