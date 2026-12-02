---
name: sa-phy-design-physical-inverse-studies
description: "Use when you need to infer hidden physical structure without confusing regularization with evidence."
---

# Design physical inverse studies

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define forward operator, measured observables, nuisance model and unknown structure.
2. Analyze nonuniqueness, observability and resolution before optimization.
3. Choose documented regularization/prior and compare transparent baseline reconstructions.
4. Validate on known synthetic cases without tuning to confirmation truth and propagate uncertainty.
5. Challenge reconstructions with alternative priors, independent measurements and model perturbations.

## Checks and failure handling

- A visually plausible reconstruction can be dominated by regularization. Fit to measured data alone does not identify unobserved structure.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

An inverse-problem identifiability and validation study. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
