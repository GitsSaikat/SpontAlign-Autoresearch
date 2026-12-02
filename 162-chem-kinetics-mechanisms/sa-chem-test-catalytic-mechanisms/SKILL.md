---
name: sa-chem-test-catalytic-mechanisms
description: "Use when you need to evaluate catalytic explanations beyond activity or fitted rate trends."
---

# Test catalytic mechanisms

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define catalyst state, active-site hypotheses, chemical environment and activity/selectivity observables.
2. Construct rivals involving active area, speciation, transport, deactivation and alternative elementary steps.
3. Derive contrasting kinetic, structural or spectroscopic predictions with site/measurement uncertainty.
4. Compare accessible calculations and supplied data under matched conditions and retain adverse evidence.
5. Choose one orthogonal prospective test and narrow claims when active-site identity or causality remains unresolved.

## Checks and failure handling

- Higher conversion, a linear Arrhenius plot or a favorable barrier alone does not identify a catalytic mechanism or active site.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A catalytic mechanism comparison and bounded validation design. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
