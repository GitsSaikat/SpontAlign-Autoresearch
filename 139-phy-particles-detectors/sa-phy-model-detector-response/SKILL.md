---
name: sa-phy-model-detector-response
description: "Use when you need to connect particle-level simulation to measured detector observables."
---

# Model detector response

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define detector geometry, materials, active regions, readout, resolution and calibration inputs.
2. Separate physical deposition, signal generation, electronics and reconstructed observable models.
3. Check tiny source/detector configurations and normalization against independent cases.
4. Propagate statistical and calibration/material/response uncertainties and evaluate selection effects.
5. Compare independently acquired response data before attributing discrepancies to new physics.

## Checks and failure handling

- Energy deposition is not automatically the measured signal. Detector/electronics assumptions can mimic spectral features.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A detector-response chain with calibration and validation evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
