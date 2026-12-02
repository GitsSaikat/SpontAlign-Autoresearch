---
name: sa-chem-study-lattice-vibrations
description: "Use when you need to interpret solid-state vibrational predictions with controlled numerical error."
---

# Study lattice vibrations

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define crystal state, mass/isotope conventions and the target phonon or thermal observable.
2. Inspect displacement/force methodology, symmetry, supercell, reciprocal sampling and force accuracy.
3. Check acoustic behavior, force constants and convergence of the actual observable.
4. Distinguish imaginary modes caused by physical instability from numerical or structural errors.
5. Compare independent spectra or thermal data and report approximation/temperature scope.

## Checks and failure handling

- A harmonic calculation does not automatically capture anharmonic stabilization, thermal transport or finite-temperature phase behavior.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A phonon/thermal-property analysis with mode and convergence evidence. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
