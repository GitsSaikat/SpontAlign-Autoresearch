---
name: sa-embed-sentence-transformers
description: "Use when you need to generate or train embeddings with Sentence Transformers."
---

# Embed and evaluate research text

## Inputs and scope

Embedding model/revision, text/domain, query/document roles, similarity metric, and labeled evaluation pairs. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect pooling, prompts, truncation, normalization, and model context limits before encoding.
2. Encode a small query/document sample and verify shape, finite values, and similarity semantics.
3. If tuning, split by independent source groups and choose a loss/negative-mining policy matched to the task.
4. Evaluate retrieval or similarity on held-out data and version embeddings with preprocessing and model identities.

## Checks and failure handling

- Check false negatives, near-duplicate leakage, and batch-dependent effects when mining examples.
- Report domain/language slices and retrieval quality; embedding similarity does not establish factual agreement.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Embedding contract, preprocessing examples, optional training recipe, and held-out quality/resource results. Record the checks executed and their evidence.

## Resources

- [references/models.md](references/models.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
