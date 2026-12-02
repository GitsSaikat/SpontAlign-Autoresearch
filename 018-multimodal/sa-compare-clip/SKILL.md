---
name: sa-compare-clip
description: "Use when you need to use or evaluate CLIP image-text embeddings and zero-shot scoring."
---

# Compare images and text with CLIP

## Inputs and scope

CLIP model/processor, image corpus, candidate text descriptions, similarity policy, and evaluation labels. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Match image/text encoders and preprocessing from the same checkpoint.
2. Normalize embeddings consistently and record whether scores are cosine similarities or temperature-scaled logits.
3. Freeze candidate labels and prompt ensembles before final evaluation.
4. Test retrieval/classification across held-out images and relevant appearance/domain slices.

## Checks and failure handling

- Check preprocessing, batch ordering, and duplicate images across splits.
- Do not interpret softmax over arbitrary candidate texts as calibrated real-world probabilities or causal visual understanding.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Embedding/prompt contract, prediction mapping, and held-out retrieval/classification and robustness results. Record the checks executed and their evidence.

## Resources

- [references/applications.md](references/applications.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
