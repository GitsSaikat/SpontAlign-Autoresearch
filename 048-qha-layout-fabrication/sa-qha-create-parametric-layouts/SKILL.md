---
name: sa-qha-create-parametric-layouts
description: "Use when you need to translate a device hypothesis into reproducible parameterized layout geometry."
---

# Create parametric quantum layouts

## Inputs and scope

Device parameters, material/layer stack, PDK/process rules, units, and target layout backend. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define physical dimensions, layers, ports, hierarchy, cell naming, and fabrication assumptions before drawing.
2. Express reusable geometry in KQCircuits or GDSFactory with explicit parameter/port contracts.
3. Test a tiny known geometry for dimensions, alignment, port orientation and polygon validity.
4. Generate only the bounded candidate set and preserve parameter-to-cell/GDS provenance.
5. Verify exported/imported geometry and separate design-rule or foundry validation from merely writing a GDS file.

## Checks and failure handling

- A generic PDK or sample layout is not a foundry-approved process.
- Snapping, Boolean operations, or unit conversion can change narrow gaps and junction dimensions.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Parameterized geometry, export/roundtrip checks, PDK assumptions, and manufacturing-validation status. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
