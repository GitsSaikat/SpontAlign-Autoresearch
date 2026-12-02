---
name: sa-train-trl
description: "Use when you need to select and configure TRL supervised, preference, or online-RL trainers."
---

# Train with TRL

## Inputs and scope

Objective, installed TRL/Transformers versions, model/tokenizer, dataset schema, and evaluation budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose SFT, pairwise preference, reward modeling, or online RL from the actual objective; inspect that trainer's current signature.
2. Render tokenized samples and validate chat templates, EOS handling, padding, and loss masks.
3. Configure one trainer with an explicit effective batch size, precision, optimizer, seed, and checkpoints.
4. Run a minimal training/export/reload cycle and compare on a frozen task evaluation.

## Checks and failure handling

- Check data requirements separately for each trainer; do not feed preference pairs into a prompt-only interface.
- Log reward/KL diagnostics only where defined and compare task performance rather than trainer loss across different objectives.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Trainer selection rationale, processed sample audit, resolved recipe, and export/evaluation evidence. Record the checks executed and their evidence.

## Resources

- [references/dpo-variants.md](references/dpo-variants.md)
- [references/online-rl.md](references/online-rl.md)
- [Execution and evidence contract](references/research-contract.md)
- [references/reward-modeling.md](references/reward-modeling.md)
- [Supporting research guide](references/seed-guide.md)
- [references/sft-training.md](references/sft-training.md)
