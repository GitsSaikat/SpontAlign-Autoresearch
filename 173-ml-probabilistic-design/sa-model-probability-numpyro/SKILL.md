---
name: sa-model-probability-numpyro
description: "Use when you need to fit and challenge probabilistic models with NumPyro and JAX."
---

# Model probability with NumPyro

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define rival generative models, target quantities, observation structure and the scientific decision.
2. Use retained primitive/inference definitions; state factorization, priors, supports, shapes, random keys and precision.
3. Check prior simulation and a known-answer fixture, keeping compilation and numerical execution separate.
4. Fit a bounded inference run; examine sampling/variational diagnostics, posterior geometry and posterior predictive checks.
5. Freeze the chosen interpretation before a held-out prediction or informative follow-up design; report uncertainty conditional on the model and sensitivity assumptions.

## Checks and failure handling

- Keep independent random keys and chain identities explicit. A fast JIT-compiled calculation and small Monte Carlo error do not establish an identified or adequate scientific model.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A reproducible probabilistic study with random-key, numerical and predictive checks. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
