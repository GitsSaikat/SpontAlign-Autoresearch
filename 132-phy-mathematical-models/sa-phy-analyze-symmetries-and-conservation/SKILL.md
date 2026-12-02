---
name: sa-phy-analyze-symmetries-and-conservation
description: "Use when you need to derive and test physical invariants and selection rules."
---

# Analyze symmetries and conservation

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define candidate symmetries, transformations, generators and boundary/source compatibility.
2. Derive conserved quantities or selection rules under explicit hypotheses.
3. Check implementation transformations and the expected effect of controlled symmetry breaking.
4. Measure discrete or trajectory-level invariant errors with the correct accounting for fluxes and forcing.
5. Use violated or preserved predictions to distinguish physical mechanisms from discretization artifacts.

## Checks and failure handling

- A conserved global quantity need not verify local dynamics. Boundary fluxes or drive terms can legitimately break conservation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A symmetry/invariant contract with discriminating perturbation tests. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
