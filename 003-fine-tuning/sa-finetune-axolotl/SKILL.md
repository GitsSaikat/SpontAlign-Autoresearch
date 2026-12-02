---
name: sa-finetune-axolotl
description: "Use when you need to configure, run, or debug a configuration-driven Axolotl fine-tuning job."
---

# Fine-tune with Axolotl

## Inputs and scope

Installed Axolotl version, model revision, dataset schema, tuning objective, and device budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the version-matched configuration schema and choose one objective and tuning mode.
2. Render representative training examples after the chat template; inspect role boundaries, EOS tokens, and loss masks.
3. Resolve packing, sequence length, quantization, adapter targets, effective batch size, and evaluation settings.
4. Prepare/cache a small dataset slice, run a short optimization job, and verify adapter or full-model export before scaling.

## Checks and failure handling

- Check that labels supervise the intended tokens and split boundaries survive packing.
- Reload the exported artifact with its base-model revision and compare holdout quality against the frozen base.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Validated configuration, processed-example inspection, smoke run, export/reload record, and comparative metrics. Record the checks executed and their evidence.

## Resources

- [references/api.md](references/api.md)
- [references/dataset-formats.md](references/dataset-formats.md)
- [references/index.md](references/index.md)
- [references/other.md](references/other.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
