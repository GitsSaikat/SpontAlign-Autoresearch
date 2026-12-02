---
name: sa-chem-design-free-energy-studies
description: "Use when you need to define a physically meaningful free-energy calculation and comparison."
---

# Design free-energy studies

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define chemical states, observable, thermodynamic path, standard state and intended comparison.
2. Inspect atom mappings, charge changes, constraints, restraints and model compatibility.
3. Choose a documented protocol with sampling and overlap diagnostics before candidate selection.
4. Verify a tiny reference transformation and freeze analysis, independent repeats and resource caps.
5. Record unresolved state, correction or source prerequisites rather than presenting an execution-ready recipe without them.

## Checks and failure handling

- An atom mapping or connected transformation network does not ensure adequate sampling or thermodynamic comparability.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A free-energy protocol and state/correction ledger. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
