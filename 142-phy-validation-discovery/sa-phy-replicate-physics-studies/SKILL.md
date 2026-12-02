---
name: sa-phy-replicate-physics-studies
description: "Use when you need to reproduce physical results and attribute discrepancies."
---

# Replicate physics studies

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover equations, inputs, source versions, units, boundary conditions, calibration and original evidence targets.
2. Reconstruct only authorized available dependencies and verify a tiny end-to-end case.
3. Execute recorded commands and retain raw outputs, versions and resource use.
4. Reconcile conventions, numerical settings, stochastic sampling and omitted data before comparing findings.
5. Classify unresolved differences as representation, numerical, model, measurement or scientific and preserve all attempts.

## Checks and failure handling

- Source inspection or replaying published reference output is not an executed reproduction. Missing native files or external data remain missing.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A replication dossier with actual execution and discrepancy evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
