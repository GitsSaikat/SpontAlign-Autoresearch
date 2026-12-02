---
name: sa-phy-specify-physical-models
description: "Use when you need to make governing equations and physical assumptions explicit."
---

# Specify physical model contracts

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define variables, parameters, domains, geometry, units, material laws, sources and observable definitions.
2. State governing equations, initial/boundary conditions, constraints and closure relations.
3. Explain approximations, scale separation and validity regimes and distinguish measured, fitted and assumed inputs.
4. Check well-posedness or identify missing conditions before numerical implementation.
5. Construct a minimal reference problem and record how model violations could mimic the target effect.

## Checks and failure handling

- A software configuration is not a substitute for a physical model specification.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A physical contract tying equations, assumptions, inputs and observables together. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
