---
name: sa-chem-compare-material-phase-stability
description: "Use when you need to evaluate chemical phase preferences with consistent reference and thermodynamic models."
---

# Compare material phase stability

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define competing phases, composition, constraints, temperature/pressure and thermodynamic potential.
2. Construct a consistent energy/reference ledger with matched electronic/structural assumptions.
3. Inspect missing competing phases, entropy contributions and model prerequisites before ranking stability.
4. Compare numerical, vibrational/configurational and model uncertainty with the proposed energy separation.
5. Report conditional stability and the independent phase evidence required for confirmation.

## Checks and failure handling

- A small zero-temperature energy ordering is not complete finite-temperature phase stability. Compare supplied energies with explicit composition, reference and thermodynamic conventions.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A phase-stability evidence ledger and uncertainty-aware conclusion. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
