---
name: sa-build-llamaindex-research
description: "Use when you need to build or evaluate a LlamaIndex document-ingestion and query workflow."
---

# Build LlamaIndex research workflows

## Inputs and scope

Source documents and rights, parser/chunking policy, embedding model, storage, and evaluation questions. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Assign stable document/chunk IDs and preserve source locations through ingestion and transformation.
2. Choose the simplest compatible index/retriever and record embedding, chunk, and filter configuration.
3. Build a small corpus and inspect retrieved passages, citations, and answer generation separately.
4. Persist/reload the index and exercise document updates/deletions before scaling ingestion.

## Checks and failure handling

- Verify source references point to actual supporting passages and access filters are applied before disclosure.
- Evaluate retrieval recall separately from answer faithfulness; changing embeddings requires deliberate reindexing.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Ingestion/index configuration, provenance map, update/reload tests, and retrieval/answer evaluation. Record the checks executed and their evidence.

## Resources

- [references/agents.md](references/agents.md)
- [references/data_connectors.md](references/data_connectors.md)
- [references/query_engines.md](references/query_engines.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
