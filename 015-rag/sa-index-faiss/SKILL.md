---
name: sa-index-faiss
description: "Use when you need to select, build, and assess an exact or approximate FAISS vector index."
---

# Build and evaluate FAISS indexes

## Inputs and scope

Vector dimension/dtype, metric, corpus IDs, representative queries, memory budget, and recall target. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Establish an exact flat-search baseline and normalize vectors only when the chosen similarity requires it.
2. Select an approximate index using measured corpus size, recall, latency, and memory needs.
3. Fit trainable indexes on representative training vectors and persist a separate stable ID mapping.
4. Sweep search parameters on development queries and freeze settings before final evaluation.

## Checks and failure handling

- Check contiguous float arrays, metric score direction, and mapping consistency after deletion or reload.
- Report recall against exact neighbors, indexing time, and latency; do not compare distance values across incompatible metrics.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Index/training configuration, ID map, persistence check, and recall-latency-memory curve. Record the checks executed and their evidence.

## Resources

- [references/index_types.md](references/index_types.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
