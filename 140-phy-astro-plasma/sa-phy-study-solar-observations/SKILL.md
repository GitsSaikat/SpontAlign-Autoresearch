---
name: sa-phy-study-solar-observations
description: "Use when you need to investigate solar measurements with calibration and geometry context."
---

# Study solar observations

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define instrument, spectral band, cadence, observing geometry and scientific observable.
2. Preserve data versions, exposure, coordinate/WCS metadata and documented calibration requirements.
3. Check alignment, resampling and time handling on a small independently inspected sample.
4. Assess projection, cadence, saturation, gaps and instrument response as rival explanations.
5. Confirm the selected physical pattern using independent channels/events where justified.

## Checks and failure handling

- Map reprojection or a normalized intensity is not a completed instrument calibration or a direct plasma parameter measurement.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A solar-observation dossier with metadata and measurement-validity checks. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
