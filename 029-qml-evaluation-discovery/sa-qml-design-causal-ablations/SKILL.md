---
name: sa-qml-design-causal-ablations
description: "Use when you need to test explanations of QML behavior with controlled component changes."
---

# Design QML causal ablations

## Inputs and scope

Mechanistic hypothesis, circuit/model, independent tasks/seeds, and candidate interventions. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map the hypothesis to an intervention on encoding, entanglers, depth, readout, gradient estimator, or noise.
2. Identify accompanying changes in parameter count, expressivity, gate count, optimizer difficulty, and shot cost.
3. Include a no-change control and an alternative intervention that tests the strongest competing account.
4. Run a frozen small matrix and report all outcomes with independent-unit uncertainty.
5. Revise the mechanism statement to the effects actually isolated; propose a new discriminating study if confounding remains.

## Checks and failure handling

- Removing entanglers may change multiple resources and function classes; do not attribute every change to entanglement alone.
- Separate ablations chosen after seeing results from prospective confirmation.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Intervention/confound matrix, raw outcomes, effect estimates, and mechanism-support assessment. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
