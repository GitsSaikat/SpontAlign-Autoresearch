---
name: sa-poem-challenge-sources-and-boundaries
description: "Use when you need to challenge electromagnetic sources and boundaries."
---

# Challenge electromagnetic sources and boundaries

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. State which device conclusion could depend on source or boundary modeling.
2. Identify intended incident content, symmetry constraints and relevant outgoing directions.
3. Implement the retained source or boundary definition and verify it in a simple reference setting.
4. Vary source duration/profile, boundary distance and applicable absorbing settings separately from geometry.
5. Retain conclusions stable under physically equivalent setups and explain remaining sensitivity.

## Checks and failure handling

- A numerical absorber, imposed symmetry or source mismatch can suppress a physical channel and produce false device performance.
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
