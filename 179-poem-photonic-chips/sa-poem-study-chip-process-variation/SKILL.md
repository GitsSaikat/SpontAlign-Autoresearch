---
name: sa-poem-study-chip-process-variation
description: "Use when you need to study chip process and wavelength variation."
---

# Study chip process and wavelength variation

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Identify the fabrication or wavelength variation that could change the design decision.
2. Separate measured process information from assumed perturbation scenarios.
3. Propagate bounded geometry or compact-model variations through the retained workflows.
4. Compare sensitivity and worst observed cases against a simple robust baseline.
5. Confirm the selected design on fresh scenarios and preserve assumptions behind any yield claim.

## Checks and failure handling

- A hypothetical parameter distribution does not establish fabrication yield or measured process capability.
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
