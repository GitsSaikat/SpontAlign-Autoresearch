---
name: sa-process-ray-data
description: "Use when you need to scale a data transformation or ingestion pipeline using Ray Data."
---

# Process datasets with Ray Data

## Inputs and scope

Input format/schema, row IDs, transformation, partitioning, resource limits, and output destination. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Establish a local reference transform before distributing it; declare schema and null/error behavior.
2. Choose row or batch operations based on the computation and inspect the lazy execution plan.
3. Set bounded concurrency, object-store usage, batch size, and GPU actor resources where needed.
4. Materialize to a new output location and preserve source IDs, partition metadata, and resumability information.

## Checks and failure handling

- Compare distributed output with the reference on a deterministic sample, accounting for nondeterministic row ordering.
- Verify no row loss or duplicate side effects on retries; report spill, serialization, and read/write bottlenecks separately.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Pipeline code/configuration, schema contract, row-count/provenance checks, and a measured execution profile. Record the checks executed and their evidence.

## Resources

- [references/integration.md](references/integration.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/transformations.md](references/transformations.md)
