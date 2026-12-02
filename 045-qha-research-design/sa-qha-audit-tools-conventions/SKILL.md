---
name: sa-qha-audit-tools-conventions
description: "Use when you need to resolve solver capabilities, source coverage, APIs, units, and data contracts before execution."
---

# Audit hardware tools and conventions

## Inputs and scope

Source snapshots, installed environment, desired physical calculation, and permitted solvers. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Read each collection date, documentation root/version, excluded content, and original source terms.
2. Match KQCircuits/GDSFactory layout, Palace/Meep fields, scqubits/SQcircuit circuit models, pyEPR quantization, QTCAD devices, and QuTiP dynamics to the required layer.
3. Inspect installed signatures and versions; verify formulas lost in HTML extraction against primary theory or version-matched official sources.
4. Specify a cross-tool contract for geometry, mesh, material, port/mode labels, units, basis, normalization, and uncertainties.
5. Run a tiny known-answer task; mark unavailable solvers, licenses, hardware, or unverified adapters as unexecuted and preserve a precise recipe.

## Checks and failure handling

- Moving latest/master documentation is not a pinned software release.
- Use the retained equations, examples and definitions that specify the chosen operation and its conventions.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Capability/version matrix, unit/interface contract, actual smoke-test evidence, and unresolved dependencies. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
