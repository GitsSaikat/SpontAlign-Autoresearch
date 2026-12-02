---
name: sa-phy-lead-discovery
description: "Use when you need to investigate a physical question through a bounded scientific cycle."
---

# Lead physics discovery

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover the physical question, prior evidence, apparatus or simulation state, authorized resources and intended observable.
2. Form rival mechanisms including a genuine effect, model mismatch, numerical artifact, calibration drift and selection.
3. Derive a discriminating prediction; choose a tractable analytic model, verified simulation or measurement design.
4. Route specialists, establish a known-answer baseline and run the smallest informative pilot.
5. Challenge favorable findings, freeze independent confirmation and revise the explanation while retaining every outcome.

## Checks and failure handling

- A converged solver and a physically correct explanation are different claims. Choose evidence appropriate to the claim.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A resumable research dossier with rival mechanisms, current evidence and one next discriminating study. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
- [Specialist routing](references/skill-routing.md)
