---
name: sa-experiment-nanogpt
description: "Use when you need to modify or reproduce a minimal GPT training experiment with nanoGPT."
---

# Experiment with nanoGPT

## Inputs and scope

Repository revision, corpus and tokenizer, target model size, split policy, and compute ceiling. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the selected repository revision and its preparation, training, and sampling scripts.
2. Split documents or independent source units before tokenization; record the binary token dtype, vocabulary, and boundary handling.
3. Establish an unchanged small baseline with resolved architecture, token batch, learning schedule, and seed.
4. Change one mechanism, train under a matched token budget, and exercise checkpoint save, reload, and sampling.

## Checks and failure handling

- Check that input and target windows are shifted correctly and validation windows do not cross the split.
- Report token exposure and validation loss for both models; do not describe a toy run as reproducing full GPT-2 training.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Runnable configuration, dataset preparation manifest, paired baseline/change results, and checkpoint metadata. Record the checks executed and their evidence.

## Resources

- [references/architecture.md](references/architecture.md)
- [references/data.md](references/data.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/training.md](references/training.md)
