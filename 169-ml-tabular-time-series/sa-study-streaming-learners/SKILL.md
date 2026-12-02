---
name: sa-study-streaming-learners
description: "Use when you need to evaluate online learning and drift adaptation with River."
---

# Study streaming learners

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/agent-security-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define event time, feature availability, label delay, the independent stream and the decision loss. Keep a fixed chronological stream and delayed-label schedule.
2. Build a River pipeline with explicit state updates. Predict each event before using its label for learning; inspect the retained progressive-validation behavior for delayed observations.
3. Compare a fixed model, an online learner and a simple adaptive baseline under the same feedback schedule, memory and time budgets.
4. Choose a monitored statistic and a documented detector such as ADWIN. Separate drift alerts from confirmed predictive degradation and specify adaptation before seeing final outcomes.
5. Evaluate cumulative and windowed loss, alert delay, false alarms, recovery cost and subgroup outcomes on untouched streams; replay known synthetic shifts to test the proposed explanation.

## Checks and failure handling

- Never shuffle a prospective stream or train on labels before they arrive. A distributional alert is not a causal diagnosis; tune thresholds and adaptation on development streams.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, measured performance and independent scientific confirmation.

## Deliverable

A chronological prediction and update ledger with delayed-label handling, drift tests and adaptation outcomes. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Study record](templates/study-record.json)
