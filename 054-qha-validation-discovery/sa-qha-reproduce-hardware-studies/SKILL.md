---
name: sa-qha-reproduce-hardware-studies
description: "Use when you need to reproduce device or architecture results with traceable model and fabrication assumptions."
---

# Reproduce a hardware study

## Inputs and scope

Primary study, source/design/data access, exact target figure/claim and resource constraints. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Extract geometry/material/process stack, Hamiltonian, units, ports/boundaries, cutoffs and measurement conditions.
2. Preserve original files and build a bounded environment, labeling unavailable solvers or hardware.
3. Reproduce the smallest analytic/reference example before the target result.
4. Compare intermediate geometry, fields, modes, spectra and metrics; change one documented discrepancy at a time.
5. Distinguish exact reproduction, approximate replication, independent reimplementation and an unexecuted plan, retaining failed attempts.

## Checks and failure handling

- Matching a final plot with different geometry or conventions does not reproduce the mechanism.
- Source rights and restricted fabrication data constrain what can be shared.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Reproduction recipe, assumption/parameter table, actual intermediate evidence and discrepancy explanation. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
