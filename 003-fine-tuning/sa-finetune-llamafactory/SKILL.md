---
name: sa-finetune-llamafactory
description: "Use when you need to prepare or troubleshoot a LLaMA-Factory training and export workflow."
---

# Fine-tune with LLaMA-Factory

## Inputs and scope

Model, dataset registration, stage, chat template, tuning mode, and installed release. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Match the dataset registration fields and selected training stage to the installed release.
2. Inspect formatted samples for instruction, conversation, preference, or multimodal data as appropriate.
3. Export a reproducible configuration from any WebUI choices; record adapter, quantization, precision, and sequence settings.
4. Run a small train/evaluate/export cycle and reload the resulting artifact outside the UI.

## Checks and failure handling

- Check that chosen/rejected pairs and conversation roles are not reversed or concatenated incorrectly.
- Keep evaluation examples out of training caches and compare the reloaded model with the same template and decoding policy.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Dataset registration, resolved training configuration, representative formatted samples, and export/evaluation report. Record the checks executed and their evidence.

## Resources

- [references/_images.md](references/_images.md)
- [references/advanced.md](references/advanced.md)
- [references/getting_started.md](references/getting_started.md)
- [references/index.md](references/index.md)
- [references/other.md](references/other.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
