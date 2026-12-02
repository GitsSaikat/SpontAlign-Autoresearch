---
name: sa-chem-select-chemical-observables
description: "Use when you need to choose chemical measurements that separate mechanisms from nuisance effects."
---

# Select discriminating chemical observables

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. List predictions for candidate spectra, concentrations, rates, energies or structural observables under rival models.
2. Compare sensitivity to the mechanism against calibration, composition, temperature, transport and model assumptions.
3. Check whether orthogonal measurements, time dependence or controlled regime changes resolve parameter degeneracy.
4. Include resolution, bandwidth, detection limits and required precision in the selection.
5. Freeze a small primary observable set and map possible results to revise, reject or continue decisions.

## Checks and failure handling

- A highly sensitive signal may also be dominated by nuisance parameters; selecting a favorable window after inspection is exploratory.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An observable/mechanism matrix and decision-linked measurement plan. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
