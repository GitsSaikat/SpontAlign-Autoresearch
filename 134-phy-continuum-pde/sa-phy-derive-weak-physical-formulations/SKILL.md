---
name: sa-phy-derive-weak-physical-formulations
description: "Use when you need to translate governing PDEs into consistent weak formulations."
---

# Derive weak physical formulations

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify governing equations, coefficient regularity, domain, initial/boundary data and physical fluxes.
2. Derive weak forms including boundary terms and identify trial/test spaces and constraints.
3. Check units, signs, coercivity or saddle-point structure and required compatibility/null-space conditions.
4. Construct a manufactured or analytic solution to verify assembly and boundary treatment.
5. Record the link from physical observable to discrete functional before solver selection.

## Checks and failure handling

- A compiled variational form can still encode the wrong boundary condition or flux sign.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A weak-form derivation and verified tiny reference problem. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
