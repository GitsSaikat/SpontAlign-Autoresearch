---
name: sa-trace-evidence-lineage
description: "Use when you need to connect research outputs to the sources and operations that produced them."
---

# Trace evidence lineage

## Inputs and scope

Source/run IDs, transformations, analysis outputs, and claims. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Assign identifiers to inputs, processing steps, outputs, and claim links.
2. Record timestamps, actors, code/configuration identities, and status per operation.
3. Trace a sample claim backward and an input forward through dependent artifacts.
4. Flag missing parents, cycles, stale outputs, and unverifiable transformations.

## Checks and failure handling

- Distinguish a declared dependency from a verified execution trace.
- Keep lineage metadata free of secret source content.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Lineage graph/manifest and a traceability-gap report. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
