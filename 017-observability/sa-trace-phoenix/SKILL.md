---
name: sa-trace-phoenix
description: "Use when you need to instrument or diagnose a model application using Phoenix/OpenTelemetry."
---

# Trace research workflows with Phoenix

## Inputs and scope

Application framework, Phoenix/OTel versions, collector destination, retention policy, and evaluation tasks. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Configure one tracer provider/export path with documented resource and span attributes.
2. Trace retrieval, model, and tool boundaries while redacting sensitive content before export.
3. Exercise nested, asynchronous, and failed requests and verify trace propagation and status attributes.
4. Link evaluation scores to immutable dataset/model versions and export useful diagnostics.

## Checks and failure handling

- Check instrumentation does not register duplicate exporters or leak content through exception fields.
- Measure collection overhead and sampling bias; absence of a trace is not evidence that a task did not run.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Collector/instrumentation recipe, redaction and propagation tests, and trace-backed diagnostic report. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
