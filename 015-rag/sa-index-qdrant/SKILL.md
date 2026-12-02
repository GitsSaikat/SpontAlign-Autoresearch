---
name: sa-index-qdrant
description: "Use when you need to build or evaluate Qdrant dense, sparse, or hybrid retrieval."
---

# Manage Qdrant collections

## Inputs and scope

Collection schema, named vectors, payload filters, deployment mode, corpus IDs, and query workload. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define vector dimensions/distances and payload types, adding indexes for measured filter needs.
2. Ingest a small corpus with stable point IDs and provenance payloads.
3. Test dense/sparse/hybrid query paths using the installed query API and document fusion settings.
4. Exercise persistence, snapshots, upsert/delete, and filtered no-match cases before scaling.

## Checks and failure handling

- Verify filters exclude unauthorized or irrelevant points before result use.
- Measure filtered recall and latency rather than assuming unfiltered benchmark behavior transfers.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Collection/query configuration, source mapping, lifecycle tests, and retrieval benchmark. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
