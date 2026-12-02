---
name: sa-index-pinecone
description: "Use when you need to create or maintain an authorized Pinecone vector-search workflow."
---

# Manage Pinecone research indexes

## Inputs and scope

Account/index destination, embedding contract, namespaces, filters, data-sharing scope, and cost budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the supported client/index API and current service configuration before provisioning.
2. Define vector dimension, metric, stable IDs, namespaces, and metadata schema.
3. Upsert a small batch and test read-after-write behavior, filtered queries, and deletion through the intended namespace.
4. Run bounded ingestion with retries and reconcile accepted vector counts with the input manifest.

## Checks and failure handling

- Check tenant/access isolation and avoid assuming namespace names alone implement authorization.
- Record consistency delay, request usage, and retention/cleanup requirements alongside retrieval metrics.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Index/schema contract, ingestion reconciliation, filter/isolation tests, and cost/quality report. Record the checks executed and their evidence.

## Resources

- [references/deployment.md](references/deployment.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
