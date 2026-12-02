---
name: sa-qml-build-quantum-generators
description: "Use when you need to implement and evaluate a quantum Born machine or related generative model."
---

# Build quantum generative models

## Inputs and scope

Target distribution/samples, bit or continuous-variable representation, circuit family, objective, and sampling budget. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify the modeled distribution and whether exact probabilities or only samples are available.
2. Choose a loss/estimator valid for that access model; handle zero probabilities without silently changing the objective.
3. Verify normalization and known small-distribution limits before training.
4. Compare with simple classical generative baselines and preserve independent training, selection, and evaluation samples.
5. Evaluate coverage, mode failure, and distributional discrepancy with uncertainty and full generation/training cost.

## Checks and failure handling

- Likelihood claims require valid likelihood access or an explicitly justified estimator.
- Good sample images or a single discrepancy metric do not establish general distribution learning.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Generator/loss contract, normalization tests, sample manifest, and held-out distribution/cost assessment. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
