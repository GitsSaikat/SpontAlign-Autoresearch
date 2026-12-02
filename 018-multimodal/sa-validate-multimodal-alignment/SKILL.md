---
name: sa-validate-multimodal-alignment
description: "Use when you need to check synchronization and correspondence across research modalities."
---

# Validate multimodal alignment

## Inputs and scope

Paired modalities, sample IDs/timestamps, coordinate systems, transforms, and task. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify temporal/spatial alignment tolerances and missing-modality behavior.
2. Trace preprocessing and pair construction to original source IDs.
3. Test known matched, shifted, shuffled, and incomplete pairs.
4. Evaluate downstream sensitivity to alignment errors and document accepted limits.

5. For visual transformations, preserve synchronized image/mask/box/keypoint identities, coordinate directions, interpolation and label filtering; test a hand-inspected geometric fixture.

## Checks and failure handling

- Do not use labels or future frames unavailable at inference.
- Check units and resampling offsets explicitly.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Alignment contract, paired-data audit, and sensitivity results. Record the checks executed and their evidence.

## Resources

- [Updated ML/GPU operation sources](references/source-excerpts.json)
- [Source-use record](references/source-use.json)

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
