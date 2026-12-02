---
name: sa-chem-study-molecular-stationary-points
description: "Use when you need to distinguish optimized geometries from physically relevant stationary states."
---

# Study molecular stationary points

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define chemical state, constraints, initial structures and the relevant potential/free-energy surface.
2. Optimize documented candidate geometries with force/step/energy criteria and retained failures.
3. Inspect gradients, Hessian modes, constraints and numerical sensitivity on the final structures.
4. Compare alternate conformers or states and verify that the stationary point matches the intended chemistry.
5. Report stable minima or candidate saddles with unresolved sampling and model assumptions.

## Checks and failure handling

- A small geometry step or one imaginary mode alone does not establish the intended minimum or transition state.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A stationary-point audit with mode identities and candidate alternatives. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
