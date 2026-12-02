---
name: sa-chem-build-chemical-predictors
description: "Use when you need to develop predictive models with chemically meaningful targets and controls."
---

# Build chemical predictors

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define chemical endpoint, assay conditions, population and intended applicability domain.
2. Audit molecular identity, duplicate measurements, censoring, batch and label reliability.
3. Choose representations and realistic molecule/scaffold/time splits before learned processing.
4. Compare simple baselines and justified models under matched information and search budgets.
5. Report held-out performance, calibration and chemical failure cases without interpreting prediction as mechanism.

## Checks and failure handling

- A random molecular split can leak scaffold or assay identity and overstate prospective chemical performance.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A reproducible predictor comparison and applicability-domain contract. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
