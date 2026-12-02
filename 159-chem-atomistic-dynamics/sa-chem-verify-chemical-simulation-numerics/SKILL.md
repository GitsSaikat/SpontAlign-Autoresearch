---
name: sa-chem-verify-chemical-simulation-numerics
description: "Use when you need to separate numerical integration error from chemical-model behavior."
---

# Verify chemical simulation numerics

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define ensemble-appropriate invariants, observable tolerances and physical reference cases.
2. Test timestep, solver/constraint tolerance, precision and boundary/electrostatic settings separately.
3. Inspect energy/temperature behavior with thermostat, barostat and external-work terms correctly interpreted.
4. Compare a method or known-answer case with different failure modes under matched conditions.
5. Report numerical verification separately from equilibration, force-field accuracy and chemical interpretation.

## Checks and failure handling

- A thermostat can hide integration error, and apparent energy conservation does not validate an inaccurate interaction model.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A numerical convergence record and remaining physical-validity obligations. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
