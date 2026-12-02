---
name: sa-analyze-blip2
description: "Use when you need to run or evaluate BLIP-2 captioning or visual question answering."
---

# Analyze images with BLIP-2

## Inputs and scope

Model/processor revision, image set, question/prompt, generation policy, and annotation/evaluation target. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Match processor, vision encoder, Q-Former, and language-model checkpoint identities.
2. Check RGB conversion, resizing, dtype, device placement, and batch ordering.
3. Generate captions/answers with frozen decoding, preserving the original image and prompt association.
4. Evaluate grounded correctness and omissions against annotated images rather than language fluency alone.

## Checks and failure handling

- Test blank, rotated, unusual-aspect, and multi-image batches where supported.
- Separate visual evidence from plausible language-model completion; mark uncertain details instead of presenting them as observations.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Processing/generation recipe, image-prediction mapping, edge-case checks, and grounded quality report. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
