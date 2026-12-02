---
name: sa-chem-test-chemical-interaction-hypotheses
description: "Use when you need to distinguish structural contacts from thermodynamic or kinetic interaction claims."
---

# Test chemical interaction hypotheses

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define whether the claim concerns geometry, association, selectivity, residence time or chemical function.
2. Inspect chemical states, environment, sampling and contact definitions.
3. Compare prespecified interaction signatures against alternatives and independent starts.
4. Test sensitivity to geometric thresholds, force fields and representation assumptions.
5. Derive orthogonal thermodynamic, kinetic or spectroscopic evidence needed for the stronger claim.

## Checks and failure handling

- A stable contact or plausible pose does not establish binding affinity, selectivity or reaction mechanism.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An interaction evidence map and bounded validation proposal. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
