---
name: sa-build-hybrid-retrieval
description: "Use when you need to combine lexical and semantic retrieval for research sources."
---

# Build hybrid retrieval

## Inputs and scope

Corpus with source IDs, queries, relevance labels, access filters, and latency budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Establish lexical and dense baselines independently.
2. Define normalization, candidate counts, fusion or reranking, and citation-preserving chunk IDs.
3. Tune on development queries and inspect failures with exact terms, numbers, and rare concepts.
4. Evaluate the frozen system on held-out queries with retrieval and downstream answer checks.

5. Compare documented lexical/semantic corpus or linguistic components against the existing retrieval baseline; preserve source offsets, train-only vocabulary fitting and independent retrieval judgments.

## Checks and failure handling

- Apply access restrictions before evidence is disclosed.
- Count reranking latency and do not fit fusion on final-test judgments.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Hybrid pipeline, source mapping, and recall/precision/latency comparison. Record the checks executed and their evidence.

## Resources

- [Updated ML/GPU operation sources](references/source-excerpts.json)
- [Source-use record](references/source-use.json)

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
