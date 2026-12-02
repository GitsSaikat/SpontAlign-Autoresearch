---
name: sa-de-lock-data-study
description: "Use when you need to prespecify data and systems comparisons so exploratory choices do not contaminate confirmation."
---

# Lock a research data study

## Inputs and scope

Question, candidate pipelines, sources, compute limits and acceptance criteria. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze cohort definition, source versions, transformations, independent units and output-equivalence requirements.
2. Define correctness, latency, throughput, memory, cost and recovery metrics appropriate to the question.
3. Lock missingness, exclusion, failure, timeout and censoring rules.
4. Separate exploratory tuning from fresh confirmation workloads and reserve protected research partitions.
5. Hash the protocol and record amendments with a finite retry/stopping budget.

## Checks and failure handling

- Do not tune transformations on protected test or future information.
- Performance comparisons need identical result semantics and declared cache state.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A versioned protocol, workload manifest and claim gate. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
