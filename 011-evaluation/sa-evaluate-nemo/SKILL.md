---
name: sa-evaluate-nemo
description: "Use when you need to configure or troubleshoot a NeMo Evaluator SDK job."
---

# Evaluate with NeMo Evaluator

## Inputs and scope

SDK/container versions, model endpoint/checkpoint, benchmark configuration, backend, and resource limits. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the version-matched configuration and adapter schema for the selected harness/backend.
2. Validate endpoint authentication, model identity, template, and generation parameters on a small sample.
3. Submit one bounded local or cluster job and retain scheduler/container IDs plus effective configuration.
4. Collect predictions and metrics, distinguishing completed, failed, and skipped benchmark components.

## Checks and failure handling

- Verify endpoint and harness adapters do not alter prompts or parsing unexpectedly.
- Reconcile scheduler success with actual result completeness and preserve raw failures for review.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Validated evaluation configuration, job/environment record, prediction coverage, and metric report. Record the checks executed and their evidence.

## Resources

- [references/adapter-system.md](references/adapter-system.md)
- [references/configuration.md](references/configuration.md)
- [references/custom-benchmarks.md](references/custom-benchmarks.md)
- [references/execution-backends.md](references/execution-backends.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
