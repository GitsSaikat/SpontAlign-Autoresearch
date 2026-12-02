---
name: sa-segment-sam
description: "Use when you need to generate or evaluate prompt-conditioned masks with Segment Anything."
---

# Segment images with SAM

## Inputs and scope

SAM variant/checkpoint, source images, point/box prompts, coordinate system, and evaluation annotations. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Match the model and processor and preserve original image dimensions and orientation.
2. Convert prompts into the processor's expected coordinates, labels, and batch shape.
3. Generate masks and map them back to the source resolution, retaining candidate scores and selection rules.
4. Evaluate overlap and boundary quality using prompts defined independently of final test labels.

## Checks and failure handling

- Test empty prompts if supported, out-of-bounds coordinates, and multiple objects.
- Distinguish model confidence from calibrated mask quality; inspect postprocessing and tiny-object failures.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Image/prompt manifest, masks and transformation metadata, edge-case checks, and segmentation measurements. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
