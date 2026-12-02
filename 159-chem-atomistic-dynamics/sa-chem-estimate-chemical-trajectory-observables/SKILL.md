---
name: sa-chem-estimate-chemical-trajectory-observables
description: "Use when you need to derive molecular observables with dependence-aware sampling uncertainty."
---

# Estimate chemical trajectory observables

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define topology, atom selections, periodic treatment, units and primary observable.
2. Validate transformations, alignment and atom identities on representative frames.
3. Inspect equilibration, autocorrelation, independent starts and rare-state transitions.
4. Estimate prespecified structural, dynamical or transport summaries with appropriate uncertainty.
5. Challenge analysis-window and observable definitions and report unresolved slow sampling.

## Checks and failure handling

- Many saved frames do not imply many independent samples; low RMSD is not convergence of every chemical observable.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An observable-level trajectory analysis and sampling audit. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
