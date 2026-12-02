---
name: sa-chem-construct-chemical-kinetic-models
description: "Use when you need to translate reaction hypotheses into balanced and testable kinetic models."
---

# Construct chemical kinetic models

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define species, elementary/effective steps, phases, conservation and the observed experiment.
2. Write stoichiometry and rate laws with consistent order, units and reverse-rate thermodynamics.
3. Inspect parameter provenance, validity ranges and whether important pathways or reservoirs are omitted.
4. Check balances, positivity and simple limits on a tiny supported model.
5. Derive predictions that distinguish the candidate from a smaller or transport-limited rival.

## Checks and failure handling

- An automatically generated mechanism is a model hypothesis, not a catalogue of experimentally established reaction steps.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A kinetic mechanism contract and reference-case checks. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
