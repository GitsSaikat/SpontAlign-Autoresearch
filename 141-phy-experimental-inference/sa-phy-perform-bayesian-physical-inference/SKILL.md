---
name: sa-phy-perform-bayesian-physical-inference
description: "Use when you need to study physical parameter uncertainty with explicit priors and validated sampling."
---

# Perform Bayesian physical inference

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define likelihood, prior, parameterization and nuisance structure from the physical observation process.
2. Check prior predictive behavior and identifiability before expensive sampling.
3. Run tiny known-posterior or simulated-data calibration cases with a finite budget.
4. Inspect convergence, effective sampling, geometry and sensitivity to starts/priors using supported diagnostics.
5. Perform posterior predictive checks and independent-data evaluation before mechanism claims.

## Checks and failure handling

- Sampler convergence does not validate the likelihood or prior. Many correlated posterior draws are not independent physical observations.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A Bayesian model and diagnostic/predictive dossier with prior sensitivity. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
