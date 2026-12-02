---
name: sa-poem-compare-model-hierarchies
description: "Use when you need to compare optical model hierarchies."
---

# Compare optical model hierarchies

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define which observation differs between a ray, scalar-wave, modal or full-vector explanation.
2. Write the scale separation and constitutive assumptions that justify each candidate model.
3. Match geometry, materials, sources, observables and normalization across the documented implementations.
4. Compare a simple shared case before challenging the models where their approximations should diverge.
5. Attribute disagreement to a specific assumption only after controlled changes and numerical convergence.

## Checks and failure handling

- Agreement between implementations with shared assumptions does not validate those assumptions against nature.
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
