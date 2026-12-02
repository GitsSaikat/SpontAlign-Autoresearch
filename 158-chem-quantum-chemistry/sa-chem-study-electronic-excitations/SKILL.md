---
name: sa-chem-study-electronic-excitations
description: "Use when you need to evaluate excited-state predictions with state tracking and method checks."
---

# Study electronic excitations

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define absorption/emission or other observable, geometry, environment, electronic states and selection rules.
2. Choose supported methods and inspect state character, oscillator strength and approximation validity.
3. Track states across geometry or parameter changes using character rather than sorted energy labels alone.
4. Challenge predictions against basis, functional/correlation, solvation and relevant reference evidence.
5. Report conditional assignments and an independently testable spectral or structural prediction.

## Checks and failure handling

- A calculated excitation energy does not by itself establish photochemical yield, lifetime or mechanism.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A state-resolved excitation report and discriminating validation plan. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
