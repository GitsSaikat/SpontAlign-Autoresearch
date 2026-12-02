---
name: sa-de-design-recoverable-workflows
description: "Use when you need to orchestrate pipeline dependencies with explicit materialization and recovery contracts."
---

# Design recoverable research workflows

## Inputs and scope

Dataset/model graph, existing scheduler, resources and completion rules. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define task/asset outputs, durable identifiers and dependency versions.
2. Separate orchestration metadata from actual data commit status.
3. Configure retry, timeout and resource policies according to operation safety.
4. Validate a tiny dependency graph with failed and partially materialized upstream tasks.
5. Record what must be rerun and prevent consumers from accepting incomplete versions.

## Checks and failure handling

- A scheduler success state does not establish data correctness.
- Use one primary orchestrator unless a concrete integration requirement justifies more.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A workflow graph, materialization contract and recovery plan. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
