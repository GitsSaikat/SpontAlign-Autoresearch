---
name: sa-de-form-data-hypotheses
description: "Use when you need to turn a data anomaly or pipeline observation into competing falsifiable explanations."
---

# Form data-engineering hypotheses

## Inputs and scope

Observed anomaly, pipeline history, expected semantics and available measurements. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the anomaly at the correct record, entity, partition or run level.
2. Propose alternatives involving source changes, join multiplicity, missingness, timing, retry behavior and genuine signal.
3. State predictions that separate alternatives and identify required independent evidence.
4. Select a minimal reproducible input or controlled pipeline perturbation.
5. Freeze refutation criteria and revise the hypothesis only with an explicit record.

## Checks and failure handling

- An unexplained data-quality alert is not proof of source corruption.
- Repeated measurements of one partition are not independent source evidence.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A hypothesis card, separating test and validity constraints. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
