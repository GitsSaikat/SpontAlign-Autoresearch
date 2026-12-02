---
name: sa-serve-sglang
description: "Use when you need to configure or evaluate SGLang structured or batched inference."
---

# Serve models with SGLang

## Inputs and scope

Model/tokenizer revision, supported server release, request schema, hardware, and latency target. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect model/backend compatibility and choose explicit context, parallelism, and memory settings.
2. Verify chat templates, stop handling, structured-output support, and request-level generation controls.
3. Exercise short, long, malformed, and cancelled requests before a load test.
4. Measure cold/warm prefix reuse, throughput, tail latency, and quality under the actual request distribution.

## Checks and failure handling

- Check cache isolation and correctness across tenants or different adapter/model identities.
- Account for scheduling and queue time; structured syntax does not establish semantic correctness.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Server/client configuration, request regression cases, and correctness/load-test report. Record the checks executed and their evidence.

## Resources

- [references/deployment.md](references/deployment.md)
- [references/radix-attention.md](references/radix-attention.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/structured-generation.md](references/structured-generation.md)
