---
name: sa-chem-audit-free-energy-corrections
description: "Use when you need to reconcile standard-state, restraint and finite-system corrections."
---

# Audit free-energy corrections

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Write the thermodynamic cycle and identify the physical quantity represented by every leg.
2. List standard-state, restraint, symmetry, charge and finite-size corrections required by that protocol.
3. Check signs, units, temperature and assumptions against the exact documented method.
4. Keep raw estimates, analytic corrections and model-dependent corrections separately attributable.
5. Reject incomplete comparisons and report unresolved corrections before ranking chemical candidates.

## Checks and failure handling

- A universal numeric correction cannot be applied without knowing stoichiometry, state definitions and the actual simulation protocol.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A correction ledger with verified signs and conditional comparison scope. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
