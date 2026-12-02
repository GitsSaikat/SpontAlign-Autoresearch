---
name: sa-train-litgpt
description: "Use when you need to implement, adapt, or debug a LitGPT model workflow."
---

# Train with LitGPT

## Inputs and scope

Task, checkpoint and tokenizer revisions, dataset split manifest, available devices, and training budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the installed LitGPT entry points and checkpoint layout; choose pretraining, full tuning, or adapter tuning explicitly.
2. Check token IDs, vocabulary size, context length, and causal-label shifting on a small batch before allocating a long run.
3. Resolve configuration with effective batch size, precision, seed, optimizer, validation interval, and checkpoint locations.
4. Run a short forward/backward job, save and reload its checkpoint, then scale only the unchanged configuration.

## Checks and failure handling

- Compare the resumed loss and tokenization with the initial run within declared numerical tolerance.
- Evaluate a frozen holdout and measure memory and tokens per second on the actual hardware; do not reuse illustrative speed or VRAM claims.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Resolved configuration, environment record, smoke log, reload check, checkpoint manifest, and held-out metrics. Record the checks executed and their evidence.

## Resources

- [references/custom-models.md](references/custom-models.md)
- [references/distributed-training.md](references/distributed-training.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/supported-models.md](references/supported-models.md)
- [references/training-recipes.md](references/training-recipes.md)
