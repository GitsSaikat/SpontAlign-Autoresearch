---
name: sa-phy-quantify-physical-uncertainty
description: "Use when you need to propagate correlated statistical and systematic uncertainties."
---

# Quantify physical uncertainty

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the estimated quantity and separate sampling, calibration, systematic, numerical and model components.
2. Specify correlations, distributions and parameter dependence instead of treating all errors as independent.
3. Use documented linear propagation or suitable sampling methods and verify small analytic cases.
4. Check nonlinearity, skewness, constraints and near-zero denominators before trusting symmetric errors.
5. Report uncertainty with units and evidence for its interpretation; preserve unquantified components explicitly.

## Checks and failure handling

- The compact uncertainties capture is mostly README/metadata and its documented propagation is not a universal nonlinear uncertainty guarantee.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A component-wise uncertainty budget and sensitivity-qualified result. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
