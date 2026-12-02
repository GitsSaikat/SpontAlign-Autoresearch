---
name: sa-phy-analyze-weighted-physical-events
description: "Use when you need to estimate event observables with consistent weights and selections."
---

# Analyze weighted physical events

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define event identity, sampling/generation process, weights, exposure/luminosity and target observable.
2. Preserve masks, selection order, missing values and event/object distinctions.
3. Check weighted sums, variances and histogram normalization on tiny hand-calculated examples.
4. Propagate efficiencies, correlations and systematic variations with explicit sampling assumptions.
5. Report selection changes and independent event counts before significance or population claims.

## Checks and failure handling

- Object counts and event counts differ. Weighted or signed samples need a justified variance model, not an automatic Poisson error.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

An event/selection contract with weighted reference and uncertainty checks. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
