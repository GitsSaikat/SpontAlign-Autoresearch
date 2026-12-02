---
name: sa-qec-design-syndrome-extraction
description: "Use when you need to build and validate repeated syndrome-measurement schedules and detector definitions."
---

# Design syndrome extraction and detectors

## Inputs and scope

Checks/logicals, reset/measurement bases, gate schedule, round boundaries, and data format. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map each physical measurement record to its intended check value, including known reference parities.
2. Define detectors as deterministic noiseless parity relations with explicit temporal and spatial boundaries.
3. Track rec offsets, repeat blocks, detector coordinates, and final data-measurement contributions.
4. Inject representative data, measurement, reset, and gate faults to verify detector and logical signatures.
5. Compare schedule changes through detector/fault mappings before benchmarking decoding.

## Checks and failure handling

- A raw syndrome bit is not always a detection event.
- Deterministic detectors alone do not prove the chosen observables encode the intended logical memory.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Extraction schedule, record-to-detector map, fault-signature cases, and logical-boundary checks. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
