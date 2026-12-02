---
name: sa-chem-infer-chemical-rate-parameters
description: "Use when you need to estimate identifiable kinetic quantities from chemical measurements."
---

# Infer chemical rate parameters

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the observation process, concentrations/activities, time scales and experimental units.
2. Inspect structural/practical identifiability before fitting all elementary rate constants.
3. Fit supported parameter combinations with calibration, dependence and numerical tolerance included.
4. Use residuals, profiles and alternate models to diagnose correlation and model mismatch.
5. Report identifiable kinetics and the additional observable needed to separate competing mechanisms.

## Checks and failure handling

- A good kinetic fit or optimizer convergence cannot uniquely establish an elementary reaction mechanism.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A kinetic-identifiability report and next informative experiment design. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
