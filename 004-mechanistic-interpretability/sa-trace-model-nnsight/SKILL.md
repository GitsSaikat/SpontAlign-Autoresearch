---
name: sa-trace-model-nnsight
description: "Use when you need to inspect or intervene on activations using NNsight."
---

# Trace models with NNsight

## Inputs and scope

Model/runtime revisions, clean and control inputs, target module, intervention, and behavioral metric. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the model graph and version-matched tracing API; choose local or explicitly authorized remote execution.
2. Trace a small batch and save only the activations needed for the stated question.
3. Apply one intervention at aligned positions with a clean, corrupted, and sham/control condition.
4. Materialize saved values after the trace completes and compute the declared behavioral comparison.

## Checks and failure handling

- Check proxy versus realized tensor shapes, token alignment, and intervention execution order.
- Treat changed activations as descriptive unless controlled interventions support a causal conclusion; record remote job and model identities.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Trace script, input/alignment manifest, intervention specification, control results, and bounded interpretation. Record the checks executed and their evidence.

## Resources

- [references/README.md](references/README.md)
- [references/api.md](references/api.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/tutorials.md](references/tutorials.md)
