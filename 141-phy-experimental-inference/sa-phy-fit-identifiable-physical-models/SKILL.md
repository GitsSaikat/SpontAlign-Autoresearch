---
name: sa-phy-fit-identifiable-physical-models
description: "Use when you need to infer physical parameters with explicit measurement and nuisance models."
---

# Fit identifiable physical models

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define physical model, observation/noise process, parameter domains and calibration nuisances.
2. Inspect structural/practical identifiability and choose parameters or measurements that resolve degeneracies.
3. Fit using supported residual/likelihood and verify the cost on tiny known-answer cases.
4. Inspect convergence, boundaries, residual structure and parameter correlation/profile uncertainty.
5. Compare rival models and untouched observations before interpreting fitted parameters as a physical explanation.

## Checks and failure handling

- A precise optimizer estimate can coexist with model misspecification or nonidentifiability. Default covariance errors can fail near boundaries or degeneracies.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

An identifiable parameter study with diagnostic and independent predictive checks. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
