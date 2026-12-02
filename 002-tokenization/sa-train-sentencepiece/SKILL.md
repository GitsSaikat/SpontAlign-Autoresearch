---
name: sa-train-sentencepiece
description: "Use when you need to train or validate a SentencePiece vocabulary for raw or multilingual text."
---

# Train SentencePiece models

## Inputs and scope

Training corpus, language coverage, normalization, reserved IDs, and subword sampling policy. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose BPE or Unigram and document Unicode normalization, character coverage, whitespace handling, and byte fallback if supported.
2. Fit only on the training corpus; record input sampling settings and corpus hashes.
3. Test mixed scripts, rare characters, repeated spaces, and leading whitespace using the exact downstream processor.
4. Export the model and vocabulary; distinguish stochastic segmentation used for training from deterministic evaluation encoding.

## Checks and failure handling

- Check unknown-token handling and reserved ID alignment with the consuming model.
- Compare reloaded encodings and language-specific token counts; do not promise lossless normalization or deterministic training without verification.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

SentencePiece model/vocabulary, training arguments, normalization examples, and reload/coverage checks. Record the checks executed and their evidence.

## Resources

- [references/algorithms.md](references/algorithms.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/training.md](references/training.md)
