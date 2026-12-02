---
name: sa-phy-interpret-quantum-observables
description: "Use when you need to connect quantum numerical outputs to physical and measurable claims."
---

# Interpret quantum observables

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define observable operators, basis, subsystem partition, normalization and measurement model.
2. Check expectation, correlation, entropy or spectrum definitions on hand-computable states.
3. Separate sampling noise, state-estimation assumptions and truncation from physical variation.
4. Assess whether rival states/models produce the same measured observables.
5. Choose an additional observable or intervention that resolves ambiguity and bound claims to actual access.

## Checks and failure handling

- An entanglement witness, entropy and experimentally reconstructed quantity have distinct assumptions. Simulated full-state access is not experimental observability.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

An observable-to-claim map with independent state checks and next measurement. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
