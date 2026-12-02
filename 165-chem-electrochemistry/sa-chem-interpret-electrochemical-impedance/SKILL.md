---
name: sa-chem-interpret-electrochemical-impedance
description: "Use when you need to evaluate EIS models with calibrated data and identifiable physical claims."
---

# Interpret electrochemical impedance

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define cell/state, perturbation amplitude, frequency range, temperature and measurement uncertainty.
2. Inspect stationarity, linearity assumptions, calibration and supported consistency diagnostics.
3. Compare physically plausible circuit/model families with explicit units, bounds and residual weighting.
4. Assess parameter identifiability, frequency-window sensitivity and alternative circuits with similar predictions.
5. Derive an independent observable or controlled regime test before assigning a unique interfacial mechanism.

## Checks and failure handling

- Equivalent circuits can be observationally indistinguishable. A consistency-test pass or low fit error does not prove a unique chemical mechanism.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An impedance model comparison and discriminating validation design. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
