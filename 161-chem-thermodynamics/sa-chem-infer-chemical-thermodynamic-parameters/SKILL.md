---
name: sa-chem-infer-chemical-thermodynamic-parameters
description: "Use when you need to estimate thermodynamic quantities without hiding model or measurement nonidentification."
---

# Infer chemical thermodynamic parameters

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define measured equilibrium/property data, physical conditions and target thermodynamic parameters.
2. Write the observation model and inspect parameter identifiability, calibration and model assumptions.
3. Fit justified parameter combinations with dependence, bounds/priors and units explicit.
4. Challenge reference-state, activity-model and temperature-range sensitivity using predictive checks.
5. Report identifiable quantities and design the next condition or measurement that separates rival explanations.

## Checks and failure handling

- A narrow fit covariance can hide systematic calibration error, parameter correlation or an inappropriate thermodynamic model.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A parameter/inference report and discriminating next measurement. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
