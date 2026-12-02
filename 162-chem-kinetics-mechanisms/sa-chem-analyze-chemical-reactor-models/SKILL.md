---
name: sa-chem-analyze-chemical-reactor-models
description: "Use when you need to interpret reactor predictions with explicit conservation and boundary assumptions."
---

# Analyze chemical reactor models

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define reactor idealization, phases, inlet/initial conditions, heat exchange and observables.
2. Check mass/element/energy accounting, thermodynamic consistency and transport assumptions.
3. Verify a tiny supported no-reaction or known-limit case before integrating a detailed mechanism.
4. Assess numerical convergence and sensitivity to uncertain rates, residence times and heat transfer.
5. Report conditional predictions and the measured evidence needed to validate the reactor model.

## Checks and failure handling

- A numerical ignition or conversion prediction is conditional on mechanism, thermal boundaries and reactor assumptions.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A verified reactor-model analysis with uncertainty and validation priorities. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
