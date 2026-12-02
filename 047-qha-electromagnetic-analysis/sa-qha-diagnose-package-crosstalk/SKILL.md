---
name: sa-qha-diagnose-package-crosstalk
description: "Use when you need to identify geometry and packaging mechanisms that create unwanted hardware interactions."
---

# Diagnose package modes and crosstalk

## Inputs and scope

Chip/package/interposer model, bonds/grounds, control/readout ports, and measured or simulated anomalies. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define intended modes/interactions and candidate parasitic package, slotline, feedthrough, or ground-return mechanisms.
2. Check simplified package limits and include relevant boundaries, bonds, dielectrics and port references.
3. Track modes with fields/overlaps as geometry changes; distinguish true hybridization from solver relabeling.
4. Use targeted geometry/grounding ablations at matched intended coupling and resource cost.
5. Confirm across operating/fabrication uncertainty and report unresolved mode, loss, and validated scope.

## Checks and failure handling

- Removing a simulated mode can move a problem outside the selected frequency window.
- A reduced circuit may omit the spatial mechanism responsible for crosstalk.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Mode/crosstalk diagnosis, controlled interventions, uncertainty and package design decision. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
