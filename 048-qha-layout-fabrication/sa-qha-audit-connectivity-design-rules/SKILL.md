---
name: sa-qha-audit-connectivity-design-rules
description: "Use when you need to check physical layout intent against ports, nets, geometry, and process constraints."
---

# Audit layout connectivity and rules

## Inputs and scope

Layout/netlist, process rule set, expected topology, and export conventions. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover the intended electrical/optical connectivity, layer transitions, grounds and exclusions.
2. Check port locations/orientations, route continuity, unintended shorts, disconnected islands and overlaps.
3. Apply the actual available DRC/netlist/LVS checks and report their rule coverage rather than claiming generic signoff.
4. Create known invalid fixtures such as a broken trace or wrong-layer connection to test detection.
5. Recheck after export/Boolean/snapping operations and preserve unresolved violations before simulation/fabrication handoff.

## Checks and failure handling

- Passing a limited rule check is not full foundry DRC/LVS signoff.
- Visually adjacent polygons do not prove the intended electrical or optical connection.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Connectivity witnesses, rule coverage/violations, roundtrip evidence, and correction priorities. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
