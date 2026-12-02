---
name: sa-study-gaussian-processes
description: "Use when you need to test function and uncertainty assumptions with GPyTorch."
---

# Study Gaussian processes

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the function-learning question, input units, observation noise, independent sampling units and a simple baseline.
2. Choose retained mean, covariance, likelihood and inference definitions consistent with the scientific assumptions.
3. Check covariance symmetry/positive semidefiniteness and a tiny reference prediction; separate latent and noisy predictive uncertainty.
4. Fit within development data and compare numerical settings, kernel assumptions and approximation choices under bounded budgets.
5. Validate predictive calibration and errors on independent inputs/groups; challenge extrapolation and retain the simplest adequate function model.

## Checks and failure handling

- Covariance kernels here describe function similarity. Jitter and scalable approximations affect numerical inference; predictive intervals remain conditional on the kernel, likelihood and data.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A Gaussian-process study with numerical checks, calibration and assumption sensitivity. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
