---
name: sa-phy-design-calibrated-physical-measurements
description: "Use when you need to link physical quantities to apparatus and traceable calibration."
---

# Design calibrated physical measurements

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define measurand, apparatus, transfer function, operating range and environmental/nuisance influences.
2. Specify calibration standards, units, reference procedures and their provenance.
3. Plan controls, blanks, repeats and independent units to separate effect from drift and background.
4. Verify acquisition parsing/timing with documented simulated devices or existing recorded data first.
5. Record calibration validity, raw observations and a finite measurement plan; execute hardware actions only within actual task authorization.

## Checks and failure handling

- Instrument communication success is not a calibrated measurement. A simulation backend does not verify a connected device or authorize physical operation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A measurand/calibration contract and verified acquisition plan. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
