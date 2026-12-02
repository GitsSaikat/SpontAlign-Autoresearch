---
name: sa-version-research-artifacts
description: "Use when you need to version code, data, analyses, and outputs with traceable dependencies."
---

# Version research artifacts

## Inputs and scope

Artifact paths/identities, source revisions, transformation commands, and retention needs. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Assign stable logical IDs and immutable content hashes where bytes are available.
2. Record parent artifacts and the code/configuration that produced each output.
3. Preserve old versions and mark supersession instead of overwriting evidence.
4. Verify a selected result can be traced back to inputs and processing.

## Checks and failure handling

- Do not confuse a mutable filename or tag with an immutable version.
- Keep sensitive content out of public manifests while retaining authorized provenance.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Artifact/dependency manifest, version policy, and traceability audit. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
