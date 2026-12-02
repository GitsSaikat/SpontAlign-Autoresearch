---
name: sa-train-hf-tokenizer
description: "Use when you need to train, inspect, or integrate a Hugging Face tokenizer."
---

# Train Hugging Face tokenizers

## Inputs and scope

Training-only corpus, normalization policy, vocabulary budget, special tokens, and consuming model. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose BPE, WordPiece, or Unigram based on the corpus and downstream compatibility; document normalization and pre-tokenization.
2. Train on the declared training corpus, reserving special token IDs and keeping evaluation text out of vocabulary fitting.
3. Inspect offsets, unknown tokens, truncation, padding, and multilingual examples, including empty and combining-character inputs.
4. Save, reload, and integrate the tokenizer with the model; resize embeddings only through an explicit model migration.

## Checks and failure handling

- Verify token IDs and special-token behavior remain identical after reload.
- Measure held-out fertility, unknown-token rate, and sequence truncation; round-trip expectations must account for intentional normalization.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Tokenizer artifacts, corpus provenance, token-ID contract, edge-case checks, and held-out coverage report. Record the checks executed and their evidence.

## Resources

- [references/algorithms.md](references/algorithms.md)
- [references/integration.md](references/integration.md)
- [references/pipeline.md](references/pipeline.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/training.md](references/training.md)
