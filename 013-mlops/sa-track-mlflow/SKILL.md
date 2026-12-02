---
name: sa-track-mlflow
description: "Use when you need to log, compare, or package research runs using MLflow."
---

# Track research runs with MLflow

## Inputs and scope

Tracking destination, run identity, metric definitions/steps, artifact locations, and privacy constraints. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define a stable run naming and parent/child scheme tied to protocol, code, and data identities.
2. Log resolved parameters, units, timestamps, raw metric references, and artifact hashes; configure explicit step semantics.
3. Test resume behavior and decide which artifacts are local versus remote before enabling autologging.
4. Export a portable run summary and verify a logged model or analysis artifact reloads where applicable.

## Checks and failure handling

- Avoid logging the same metric at incompatible step units or silently overwriting parameters.
- Inspect autologged content for credentials/private data and verify artifact paths are accessible to collaborators.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Tracking configuration, linked run IDs, resume/export checks, and a portable artifact index. Record the checks executed and their evidence.

## Resources

- [references/deployment.md](references/deployment.md)
- [references/model-registry.md](references/model-registry.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/tracking.md](references/tracking.md)
