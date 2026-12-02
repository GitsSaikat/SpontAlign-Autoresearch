---
name: sa-cc-transfer-model-bounds
description: "Use when you need to justify complexity preservation when changing representations, machines, or program abstractions."
---

# Transfer bounds across computation models

## Inputs and scope

Source and target semantics, known bounds and proposed translation. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the translation on inputs, states and outputs, with validity and size bounds.
2. State the simulation direction and which source steps are represented by target steps.
3. Bound per-step and initialization overhead, including arithmetic and representation growth.
4. Compose overhead functions explicitly and discharge closure conditions.
5. Check whether the transfer preserves time, space, probabilities and uniformity separately; weaken only with a recorded explanation.

## Checks and failure handling

- Semantic equivalence does not imply equal complexity.
- Two upper bounds cannot establish a matching lower bound across models.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A transfer theorem or obligation map with explicit resource overhead and scope. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
