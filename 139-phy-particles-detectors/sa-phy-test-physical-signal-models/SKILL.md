---
name: sa-phy-test-physical-signal-models
description: "Use when you need to evaluate candidate signals with nuisance and selection-aware inference."
---

# Test physical signal models

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define signal/background hypotheses, sampling model, nuisance parameters and data-selection protocol.
2. Check likelihood/cost normalization and identifiability on known-answer synthetic cases.
3. Fit with documented boundaries, convergence diagnostics and uncertainty methods.
4. Account for searched masses/frequencies/windows or alternate models and assess systematic/model sensitivity.
5. Freeze independent confirmation and separate a statistical anomaly from a physical discovery.

## Checks and failure handling

- A local fit significance is not automatically a global discovery significance. Boundary and small-sample regimes may require calibrated inference.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A signal-model dossier with nuisance, trials and confirmation evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
