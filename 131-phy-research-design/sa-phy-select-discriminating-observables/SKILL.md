---
name: sa-phy-select-discriminating-observables
description: "Use when you need to choose measurements that separate rival physical explanations."
---

# Select discriminating physical observables

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. List observable predictions under each mechanism and identify parameter degeneracies.
2. Compare sensitivity to the scientific effect against nuisance, calibration and numerical changes.
3. Study whether ratios, correlations, time dependence or controlled perturbations improve discrimination.
4. Include measurement bandwidth, resolution, noise and accessible regimes in the design.
5. Select a small observable set and define how each possible result changes model confidence.

## Checks and failure handling

- A highly sensitive observable can also be highly sensitive to nuisance parameters. Selection after seeing confirmation outcomes is exploratory.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

An observable/design matrix and a decision-linked evidence plan. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
