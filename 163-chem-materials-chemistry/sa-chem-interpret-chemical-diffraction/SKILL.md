---
name: sa-chem-interpret-chemical-diffraction
description: "Use when you need to evaluate structural hypotheses using calibrated diffraction and refinement."
---

# Interpret chemical diffraction

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define specimen, radiation/wavelength, instrument geometry and competing structural hypotheses.
2. Validate detector calibration, masks, corrections, integration and uncertainty before refinement.
3. Fit documented structural/profile models with constrained parameters and appropriate background/phase alternatives.
4. Inspect residual patterns, covariance, texture, instrumental broadening and independent chemical constraints.
5. Report supported structures and unresolved phase/parameter ambiguity rather than fit quality alone.

## Checks and failure handling

- A lower refinement residual does not uniquely identify a structure or validate unconstrained occupancy/thermal parameters.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A calibrated diffraction/refinement report with rival structural models. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
