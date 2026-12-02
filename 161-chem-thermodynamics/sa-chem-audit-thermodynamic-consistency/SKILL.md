---
name: sa-chem-audit-thermodynamic-consistency
description: "Use when you need to check chemical free-energy ledgers and cycles under compatible conventions."
---

# Audit thermodynamic consistency

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Enumerate states and cycle legs with chemical identities, energy kinds, units and physical conventions.
2. Check stoichiometric/charge meaning and match temperature, phase, solvent and standard states before arithmetic.
3. Convert only compatible energy units and compute signed closure or equilibrium-consistency residuals.
4. Compare residuals with justified tolerances and covariance-aware uncertainty; diagnose inconsistent legs rather than adjusting them silently.
5. Report algebraic checks separately from chemical balance, physical model validity and experimental confirmation.

## Checks and failure handling

- Cycle closure can fail because states or conventions differ; successful closure alone cannot validate every underlying chemical calculation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A thermodynamic consistency ledger with diagnosed discrepancies. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
- [Thermodynamic cycle checker](scripts/check_thermodynamic_cycle.py): run `python scripts/check_thermodynamic_cycle.py templates/thermodynamic-cycle.json` from the bundle directory. The [example cycle](templates/thermodynamic-cycle.json) demonstrates compatible-unit closure; the checker does not establish chemical identity, balance or experimental accuracy.
