---
name: sa-chem-define-chemical-systems
description: "Use when you need to make chemical states and conditions explicit before comparison."
---

# Define chemical system contracts

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define components, phases, composition, charge, spin, stereochemistry and physical conditions.
2. Record whether species labels distinguish protonation, tautomer, solvation, conformer and aggregation state.
3. Link each observable to a chemical quantity with units and a sampling/measurement process.
4. Check that the comparison preserves the intended system or explicitly changes its thermodynamic question.
5. Freeze the system dictionary, assumptions and missing state information before calculations.

## Checks and failure handling

- Matching molecular formulas or identifiers does not ensure matching chemical states or comparable measurements.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A chemical system/state contract and observable dictionary. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
