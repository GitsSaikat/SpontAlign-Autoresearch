---
name: sa-compile-research-artifacts
description: "Use when you need to convert papers, code, notes, or logs into a source-grounded research artifact."
---

# Compile research artifacts

## Inputs and scope

Source files/revisions, extraction scope, required artifact schema, and any access constraints. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inventory and hash sources, separating direct observations from reconstructions or missing content.
2. Extract questions, claims, methods, assumptions, and evidence with precise page/section/row/code references.
3. Populate artifact records with stable IDs and explicit status, retaining original tables and labeling derived subsets separately.
4. Validate cross-references, numeric fidelity, and coverage; create only the nodes supported by available material.

## Checks and failure handling

- Never invent experiments, dead ends, minimum claim counts, or historical decisions to fill a template.
- Label inferred process graphs and extracted code stubs honestly; structured documentation is not necessarily executable research.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Research artifact, source/provenance manifest, coverage report, and explicit unknowns. Record the checks executed and their evidence.

## Resources

- [references/ara-schema.md](references/ara-schema.md)
- [references/exploration-tree-spec.md](references/exploration-tree-spec.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/validation-checklist.md](references/validation-checklist.md)
