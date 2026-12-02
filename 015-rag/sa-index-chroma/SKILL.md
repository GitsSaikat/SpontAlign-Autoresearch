---
name: sa-index-chroma
description: "Use when you need to build or maintain a Chroma embedding collection."
---

# Index research documents with Chroma

## Inputs and scope

Document/chunk IDs, embedding model/revision, dimension, distance metric, filters, and persistence mode. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Create a collection contract with explicit embedding and metric identities before ingestion.
2. Upsert a small deterministic corpus with stable IDs and source metadata.
3. Query with positive, negative, and filtered cases, checking empty and no-match responses.
4. Test persistence/reload and incremental update/delete behavior before ingesting the full corpus.

## Checks and failure handling

- Verify repeated ingestion does not duplicate chunks and changed embeddings are not mixed silently.
- Compare retrieval with a small exact/reference search and record score direction and metadata filter semantics.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Collection contract, ingestion manifest, persistence/update checks, and retrieval quality results. Record the checks executed and their evidence.

## Resources

- [references/integration.md](references/integration.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
