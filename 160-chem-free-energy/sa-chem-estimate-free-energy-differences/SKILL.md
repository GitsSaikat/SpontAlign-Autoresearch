---
name: sa-chem-estimate-free-energy-differences
description: "Use when you need to analyze equilibrium samples with justified free-energy estimators."
---

# Estimate free-energy differences

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define reduced-potential conventions, temperature, states, sample counts and origin of the data.
2. Inspect equilibration and dependence before justified subsampling or correlation-aware analysis.
3. Apply a supported estimator and inspect overlap, convergence and effective sampling.
4. Compare independent runs and forward/reverse or other prespecified diagnostic estimates.
5. Report uncertainty and estimator/model assumptions, keeping failed or disconnected cases visible.

## Checks and failure handling

- Small estimator error bars can miss unsampled states or model bias; numerical solution of MBAR does not establish overlap.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A free-energy estimate with overlap and sampling evidence. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
