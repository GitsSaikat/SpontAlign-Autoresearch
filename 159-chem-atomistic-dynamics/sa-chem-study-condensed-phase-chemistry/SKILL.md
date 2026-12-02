---
name: sa-chem-study-condensed-phase-chemistry
description: "Use when you need to evaluate molecular organization and transport under explicit physical models."
---

# Study condensed-phase chemical behavior

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define phase, composition, interfaces, thermodynamic conditions and chemical observable.
2. Choose interaction and sampling assumptions consistent with those conditions and possible phase changes.
3. Check finite size, boundary effects, equilibration and conservation before measuring organization or transport.
4. Estimate prespecified correlation or transport quantities with suitable time windows and uncertainty.
5. Compare independent evidence and report phase/model dependence and rival structural explanations.

## Checks and failure handling

- Numerical or thermostat-induced transport can mimic physical diffusion, and a finite simulation may remain in a metastable phase.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A conditional condensed-phase study with finite-size/sampling diagnostics. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
