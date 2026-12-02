---
name: sa-phy-analyze-astrophysical-fields
description: "Use when you need to extract physical observables from mesh and particle simulations."
---

# Analyze astrophysical simulation fields

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define simulation code/version, coordinates, fields, units, resolution and target observable.
2. Inspect frontend interpretation, derived fields, particle/mesh weighting and domain selection.
3. Check slices, projections, profiles and integrals on small synthetic fields.
4. Compare resolution/selection effects and preserve physical normalization and uncertainty.
5. Link apparent structures to competing physical and numerical explanations rather than visualization alone.

## Checks and failure handling

- A projection can hide line-of-sight structure and weighting artifacts. Attractive visualization is not a quantitative detection.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A field-analysis contract and verified observable extraction. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
