---
name: sa-chem-audit-chemical-units
description: "Use when you need to prevent unit and normalization errors in chemical comparisons."
---

# Audit chemical units and reference conventions

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Record dimensional units, per-particle/per-mole normalization, concentration/activity basis and temperature scale.
2. Trace conversions for energies, rates, pressure, frequencies, lengths and electrochemical potentials.
3. Preserve standard states, solvent, reaction stoichiometry and electrode references rather than converting labels alone.
4. Check a tiny hand-computable case and predictable scaling with independent arithmetic.
5. Reject or qualify comparisons whose physical conventions remain incompatible.

## Checks and failure handling

- Electronic energy, enthalpy, Gibbs energy and activation free energy are not interchangeable. A standard-state change can alter reaction free energy.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A unit/reference dictionary and verified comparison ledger. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
