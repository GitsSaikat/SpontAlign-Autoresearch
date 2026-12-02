---
name: sa-qha-prepare-fabrication-handoff
description: "Use when you need to produce a reviewable fabrication or solver handoff with preserved provenance and assumptions."
---

# Prepare a hardware design handoff

## Inputs and scope

Frozen design, authorized process/PDK, review target, and required deliverables. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze geometry, parameter table, layer map, ports/netlist, coordinate units, and intended stack.
2. Bundle available DRC/connectivity and solver-convergence evidence with explicit untested rules.
3. Verify exported artifacts, checksums, version/PDK provenance and required dependency availability.
4. Identify consequential fabrication, hardware-control, sharing or purchasing actions that need explicit user authorization.
5. Deliver a concrete review package and stop before an unauthorized external/fabrication action; preserve the original design and amendments.

## Checks and failure handling

- Preparing files does not mean a chip was fabricated or measured.
- Do not include restricted foundry/IP material in shareable artifacts without permission.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Frozen reviewable geometry/model package, evidence, unresolved checks, and authorized next action. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
