---
name: sa-chem-study-solid-state-electronic-structure
description: "Use when you need to compare periodic chemical predictions with matched numerical and physical assumptions."
---

# Study solid-state electronic structure

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define crystal, electronic/magnetic state, observable, pseudopotential/basis and boundary assumptions.
2. Choose supported documented calculations and converge cutoffs, grids/k-points and SCF separately.
3. Check occupations, state continuity, geometry and comparable energy normalization.
4. Assess functional, finite-size and pseudopotential/basis uncertainty relative to the chemical effect.
5. Report conditional predictions from the selected, explicitly documented engine operation and its input definitions.

## Checks and failure handling

- Choose the retained CP2K, QE or PySCF operation with explicit input definitions. Treat historical reference outputs as comparison fixtures and record new runs separately.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A periodic electronic-structure protocol and observable-level convergence report. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
