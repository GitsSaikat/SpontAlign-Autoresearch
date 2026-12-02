---
name: sa-phy-build-competing-physical-models
description: "Use when you need to translate physical intuition into competing quantitative mechanisms."
---

# Build competing physical models

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define system boundaries, states, degrees of freedom, interactions, conservation laws and observables.
2. Write the smallest governing equations or Hamiltonian consistent with the proposed mechanism.
3. Construct a rival model that reproduces the leading observation and derive a regime or observable where predictions differ.
4. Inspect dimensional consistency, assumptions and tractable limits before fitting parameters.
5. Choose a controlled perturbation, measurement or simulation that can discriminate models within budget.

## Checks and failure handling

- Agreement on one observable often leaves mechanisms underdetermined. Mark degenerate parameter combinations and indistinguishable predictions.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A model comparison with assumptions, equations and discriminating evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
