---
name: sa-chem-compare-computed-chemical-affinities
description: "Use when you need to relate conditional free energies to experimental chemical observables."
---

# Compare computed chemical affinities

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the experimental equilibrium, chemical species, temperature, solvent and standard-state convention.
2. Match computed and measured quantities including protonation, aggregation and assay conditions.
3. Compare effects and uncertainties on held-out compounds/conditions without recalibrating to every result.
4. Investigate discrepancies through sampling, force field, chemical state and measurement alternatives.
5. Report the supported ranking or quantitative relation and an independently testable next prediction.

## Checks and failure handling

- A computed binding free energy is not automatically comparable to an assay IC50 or a differently defined equilibrium constant.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A state-matched computation/experiment comparison and discrepancy analysis. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
