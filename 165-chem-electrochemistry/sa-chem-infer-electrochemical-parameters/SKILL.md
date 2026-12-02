---
name: sa-chem-infer-electrochemical-parameters
description: "Use when you need to estimate identifiable electrochemical quantities from controlled observations."
---

# Infer electrochemical parameters

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define target parameters, measured quantities, units, cell/state and independent experimental units.
2. Assess sensitivity and parameter degeneracy before fitting a detailed circuit or battery model.
3. Include calibration, geometry, thermal and temporal nuisance uncertainty in the observation model.
4. Use profiles/predictive checks and alternate models to diagnose nonidentification.
5. Report identifiable combinations and propose one feasible independent measurement or protocol that separates rivals.

## Checks and failure handling

- A narrow conditional fit covariance can hide area error, correlated parameters or a wrong physical model.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An electrochemical identifiability report and next informative study. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
