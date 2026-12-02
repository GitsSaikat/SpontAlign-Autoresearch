---
name: sa-phy-study-vibrations-and-phonons
description: "Use when you need to investigate vibrational spectra and stability with controlled force constants."
---

# Study vibrations and phonons

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define equilibrium structure, mass/isotope conventions, force calculator and displacement protocol.
2. Check relaxation/force accuracy before constructing force constants.
3. Converge supercell, displacement amplitude, electronic inputs and reciprocal sampling.
4. Inspect acoustic behavior, symmetry and applicable sum rules and track imaginary modes.
5. Distinguish genuine instability from incomplete relaxation, numerical noise or interpolation and propose an independent check.

## Checks and failure handling

- An imaginary frequency can be a physical instability or a numerical artifact; enforcing a sum rule does not establish force accuracy.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A vibrational study with force, symmetry and convergence evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
