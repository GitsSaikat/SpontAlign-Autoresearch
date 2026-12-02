---
name: sa-model-probability-pyro
description: "Use when you need to compare probabilistic explanations using Pyro."
---

# Model probability with Pyro

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the observations, latent quantities, independent units and competing generative explanations.
2. Write the factorization, likelihood, priors and plate/event dimensions; choose retained inference definitions matching the model.
3. Check simulation and log-probability on a tiny known-answer case before fitting real observations.
4. Diagnose variational or sampling behavior, parameter identifiability and posterior predictive discrepancies; examine justified prior sensitivity.
5. Challenge the model on protected observations or a discriminating design; keep numerical inference diagnostics separate from support for the scientific explanation.

## Checks and failure handling

- An optimized ELBO or apparently converged chain does not establish model adequacy. Preserve conditioning, event dimensions and observation/latent uncertainty.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

An explicit probabilistic model, inference checks and predictive model criticism. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
