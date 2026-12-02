---
name: sa-phy-audit-physical-discovery-evidence
description: "Use when you need to match physics claims to the strongest evidence actually obtained."
---

# Audit physical discovery evidence

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. List each claim and its required analytical, numerical, experimental and novelty obligations.
2. Link claims to raw measurements/calculations, assumptions, independent units and checks actually performed.
3. Separate source inspection, syntax/API checks, conditional simulations, empirical results and independent confirmation.
4. Inspect selection, multiplicity, calibration, refinement and model-discrepancy threats.
5. Publish a precise current conclusion and unresolved obligations without promoting proposals to findings.

## Checks and failure handling

- Neither a small p-value, stable solver residual nor compelling visualization alone establishes a new physical discovery.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A claim-to-evidence ledger and justified current scientific statement. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
