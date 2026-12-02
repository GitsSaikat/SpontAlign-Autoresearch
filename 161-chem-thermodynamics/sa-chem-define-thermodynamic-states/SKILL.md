---
name: sa-chem-define-thermodynamic-states
description: "Use when you need to make chemical equilibrium and property comparisons physically comparable."
---

# Define thermodynamic state contracts

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define phases, composition, temperature, pressure and independent state variables.
2. Record mass/mole bases, activities, reference states and thermodynamic potential.
3. Check phase stability and whether a requested state is physically admissible or metastable.
4. Validate units and reference conventions with a tiny known case.
5. Freeze state definitions and identify unsupported extrapolation before evaluating properties.

## Checks and failure handling

- Equal numeric temperature/pressure inputs do not ensure matching composition, phase or reference-state meaning.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A thermodynamic state dictionary and compatibility audit. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
