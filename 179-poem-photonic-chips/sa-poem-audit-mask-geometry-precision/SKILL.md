---
name: sa-poem-audit-mask-geometry-precision
description: "Use when you need to audit mask geometry and design-rule checks."
---

# Audit mask geometry and design-rule checks

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Identify critical feature dimensions, layer relations and technology-rule assumptions.
2. Record file units, database precision and transformation behavior before geometry operations.
3. Check a simple Boolean/reference case and round-trip the exported layout.
4. Inspect numerical slivers, snapped features and the exact rules executed by the verification workflow.
5. Compare intended physical dimensions with the final geometry and retain rule-deck provenance.

## Checks and failure handling

- Passing a partial or generic rule set does not establish compliance with a particular foundry process.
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
