---
name: sa-train-grpo
description: "Use when you need to implement or diagnose group-relative policy optimization."
---

# Train with GRPO

## Inputs and scope

Prompt-only training split, policy/tokenizer revisions, reward specification, group size, and evaluation set. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Unit-check the reward on correct, incorrect, malformed, empty, and adversarial completions before training.
2. Inspect prompt/completion masks, termination behavior, group construction, and the installed trainer's advantage normalization.
3. Run a short update with logged reward components, group variance, response lengths, KL where used, entropy, and gradient norms.
4. Evaluate frozen prompts with independent correctness checks and a fixed generation budget.

## Checks and failure handling

- Diagnose zero reward variance and length/format exploitation before increasing training scale.
- Do not require a particular loss sign or monotonically decreasing entropy; assess correctness and diversity alongside reward.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Reward tests, resolved GRPO recipe, short-run diagnostics, and held-out correctness/resource comparison. Record the checks executed and their evidence.

## Resources

- [examples/reward_functions_library.py](examples/reward_functions_library.py)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [Templates](templates/) — inspect only the relevant variant.
- [Examples](examples/) — inspect only the relevant variant.
