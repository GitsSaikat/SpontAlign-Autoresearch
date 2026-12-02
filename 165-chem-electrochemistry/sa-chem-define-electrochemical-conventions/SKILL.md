---
name: sa-chem-define-electrochemical-conventions
description: "Use when you need to preserve physical meaning in electrochemical measurements and models."
---

# Define electrochemical conventions

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define electrodes, electrolyte, cell geometry, area normalization, temperature and state/history.
2. Record current/sign conventions, reference electrode, potential scale and concentration/activity units.
3. Trace conversions and distinguish cell voltage, overpotential, resistance, conductivity and interfacial quantities.
4. Check tiny known cases, series/parallel limits and geometry scaling before comparisons.
5. Freeze conditions and report quantities whose normalization or reference remains uncertain.

## Checks and failure handling

- A smaller fitted resistance does not automatically imply higher intrinsic conductivity or catalytic activity.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An electrochemical state/convention contract and comparison audit. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
