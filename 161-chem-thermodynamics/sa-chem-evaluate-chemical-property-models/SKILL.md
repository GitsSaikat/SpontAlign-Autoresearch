---
name: sa-chem-evaluate-chemical-property-models
description: "Use when you need to calculate chemical properties with transparent provenance and validity ranges."
---

# Evaluate chemical property models

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define property, chemical identity, phase, units and required precision.
2. Inspect correlation/data sources, valid ranges, reference conventions and fallback behavior.
3. Compare a tiny known case and multiple justified sources without treating shared data as independent.
4. Propagate parameter/input uncertainty and flag extrapolation or near-critical instability.
5. Report provenance, sensitivity and whether accuracy supports the chemical decision.

## Checks and failure handling

- A returned property value is not a measured fact or an accuracy guarantee outside the correlation domain.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A property provenance and uncertainty report. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
