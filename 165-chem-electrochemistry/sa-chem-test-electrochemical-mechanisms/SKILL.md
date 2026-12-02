---
name: sa-chem-test-electrochemical-mechanisms
description: "Use when you need to distinguish electrochemical explanations from transport and measurement artifacts."
---

# Test electrochemical mechanisms

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the claimed interfacial, transport or degradation mechanism and relevant operating state.
2. Construct rivals involving active area, contact, electrolyte, temperature, transport and equivalent-model ambiguity.
3. Derive contrasting measurable predictions with reference/normalization uncertainty included.
4. Compare supported existing evidence and design a bounded orthogonal prospective test.
5. Retain null/adverse evidence and narrow the mechanism claim when predictions remain indistinguishable.

## Checks and failure handling

- Impedance, capacity or overpotential improvements alone do not identify the chemical mechanism responsible.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A rival-mechanism map and independently evaluable electrochemical study. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
