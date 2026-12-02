---
name: sa-finetune-unsloth
description: "Use when you need to use Unsloth acceleration for a compatible fine-tuning workload."
---

# Fine-tune with Unsloth

## Inputs and scope

Supported model family, Unsloth/PyTorch versions, dataset format, hardware, and export target. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Check model and hardware support against the installed release before enabling patched kernels or quantization.
2. Apply the correct conversation template and inspect token-level supervision on representative samples.
3. Establish a small run with explicit adapter targets, seed, context length, and effective batch size.
4. Export to the intended adapter, merged, or conversion format and reload it through that target runtime.

## Checks and failure handling

- Compare short-run loss and outputs with a compatible reference implementation when changing acceleration settings.
- Measure speed and peak memory locally and retain quality checks; acceleration alone does not establish better model quality.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Environment and training recipe, sample-label audit, measured resource use, and verified export. Record the checks executed and their evidence.

## Resources

- [references/index.md](references/index.md)
- [references/llms-full.md](references/llms-full.md)
- [references/llms-txt.md](references/llms-txt.md)
- [references/llms.md](references/llms.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
