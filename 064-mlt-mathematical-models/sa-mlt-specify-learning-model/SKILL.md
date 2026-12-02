---
name: sa-mlt-specify-learning-model
description: "Use when you need to define the objects and quantifiers that connect a learning algorithm to its intended theorem."
---

# Specify a learning-theory model

## Inputs and scope

Learning task, data-generating process, hypothesis class, algorithm and proposed guarantee. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define sample space, measurable objects, hypothesis/predictor class, loss and algorithm map.
2. State sample access, independence, adaptivity, realizability, noise and information available to the learner.
3. Specify the estimand and guarantee with quantifier order over distributions, samples, algorithm randomness and confidence.
4. Separate finite-dimensional surrogates and computational models from the original question.
5. Construct minimal examples and prove model-to-claim correspondence before downstream reasoning.

## Checks and failure handling

- A quantifier swap can turn a valid distribution-dependent theorem into a false universal claim.
- Measurability and existence of an optimizer cannot be assumed implicitly.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A model contract and exact target statement with a semantic-adequacy map. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
