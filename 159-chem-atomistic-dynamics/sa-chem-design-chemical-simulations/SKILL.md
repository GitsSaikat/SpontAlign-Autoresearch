---
name: sa-chem-design-chemical-simulations
description: "Use when you need to choose atomistic simulations that can answer a chemical question."
---

# Design chemical simulations

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define chemical system, hypothesis, observable and rival explanation before choosing a simulator.
2. Specify interactions, force-field versions, units, topology, phases, boundaries and ensemble.
3. Choose equilibration, integration, constraints, sampling and finite resource caps matched to the observable.
4. Verify a tiny supported case with conservation and numerical checks before scale-up.
5. Freeze candidate/analysis choices and retain untested physical assumptions and failed runs.

## Checks and failure handling

- An engine executing successfully does not validate the force field, chemical state or sampling regime.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A physical simulation contract and bounded observable-driven protocol. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
