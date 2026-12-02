---
name: sa-chem-study-chemical-interfaces
description: "Use when you need to test interfacial chemical hypotheses under explicit boundary and state assumptions."
---

# Study chemical interfaces

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define surfaces/phases, termination, composition, chemical potentials, charge and the interfacial observable.
2. Inspect slab thickness, vacuum/boundaries, matching strain, constraints and reservoir definitions.
3. Converge numerical and finite-size effects while retaining physically comparable interfaces.
4. Compare adsorption or interfacial models against speciation, reconstruction and environment alternatives.
5. Derive an independently testable prediction and report unsupported extrapolation to operating conditions.

## Checks and failure handling

- An optimized vacuum slab or lattice match does not establish the active interface in solution or under applied potential.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An interface model comparison and environment-aware validation plan. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
