---
name: sa-validate-inference-contracts
description: "Use when you need to check portable behavior across model-serving backends."
---

# Validate inference contracts

## Inputs and scope

Request/response schema, templates, sampling, streaming, stop behavior, and candidate backends. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define supported fields and explicit unsupported-feature errors.
2. Run deterministic small cases for tokenization, limits, stop strings, and structured outputs.
3. Test cancellation, partial streams, timeout, and malformed inputs.
4. Compare outputs semantically or numerically under an appropriate tolerance.

5. For converted inference, check color order, layout, scaling, dtype, dynamic shape and output semantics against an unchanged model reference on edge and representative inputs.

## Checks and failure handling

- API-shape compatibility does not guarantee identical model behavior.
- Check model identity and effective generation settings in each backend.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Contract cases, backend capability matrix, and compatibility report. Record the checks executed and their evidence.

## Resources

- [Updated ML/GPU operation sources](references/source-excerpts.json)
- [Source-use record](references/source-use.json)

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
