---
name: sa-trace-langsmith
description: "Use when you need to instrument and evaluate model/tool traces using LangSmith."
---

# Trace research workflows with LangSmith

## Inputs and scope

Application, trace destination, privacy policy, run IDs, evaluation dataset, and sampling budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define trace/span boundaries around retrieval, generation, tools, and validation with stable task/run identifiers.
2. Redact sensitive inputs before transport and explicitly select which content and metadata are captured.
3. Instrument a representative success, timeout, retry, and failed-tool path and inspect parent/child relationships.
4. Attach versioned evaluator feedback and export traces needed to reproduce diagnosed failures.

## Checks and failure handling

- Check duplicate callbacks, missing spans, and accidental double counting of token/cost metrics.
- Treat evaluator feedback as a measurement with its own uncertainty; sampled traces do not represent all traffic automatically.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Instrumentation/privacy configuration, trace examples, evaluator provenance, and a reproducible failure analysis. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
