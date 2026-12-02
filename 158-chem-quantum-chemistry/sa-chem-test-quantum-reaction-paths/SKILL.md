---
name: sa-chem-test-quantum-reaction-paths
description: "Use when you need to evaluate candidate chemical pathways beyond a single barrier calculation."
---

# Test quantum reaction paths

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define reactant/product states, stoichiometry, candidate mechanisms and physical environment.
2. Locate candidate paths/saddles using documented methods with appropriate electronic-state continuity.
3. Inspect the unstable mode and verify connectivity by a justified path-following or displacement test.
4. Compare competing paths with matched energy/free-energy definitions and uncertainty.
5. Derive kinetic or selectivity predictions and identify missing solvent, dynamics or ensemble evidence.

## Checks and failure handling

- One imaginary frequency does not prove connectivity, and a lower electronic barrier does not establish the operative solution mechanism.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A pathway/connectivity audit and conditional mechanistic comparison. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
