---
name: sa-evaluate-llava
description: "Use when you need to run or assess LLaVA image-conditioned dialogue."
---

# Evaluate LLaVA visual conversations

## Inputs and scope

Compatible model/projector/tokenizer, image processor, conversation template, questions, and generation settings. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify the exact LLaVA variant and its supported model-loading path.
2. Inspect image tokens, conversation roles, preprocessing, and image-to-question alignment.
3. Test single-turn and multi-turn inference without accidentally carrying an unrelated image or conversation state.
4. Evaluate image-grounded accuracy with controlled missing-image or perturbed-image comparisons where appropriate.

## Checks and failure handling

- Check that the image encoder/projector actually receives the intended image tensors.
- Distinguish fluent answers from visual grounding and report hallucinations and abstentions explicitly.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Model/template/processor contract, conversation tests, and grounded answer evaluation. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/training.md](references/training.md)
