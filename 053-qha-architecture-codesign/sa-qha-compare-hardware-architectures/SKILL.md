---
name: sa-qha-compare-hardware-architectures
description: "Use when you need to evaluate architecture choices under matched physical tasks and resource constraints."
---

# Compare hardware architectures fairly

## Inputs and scope

Candidate devices/connectivity, target workload/operation, operating assumptions and resource budget. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define architecture-level success and costs before selecting a favored platform or topology.
2. Trace device parameters to operations, readout, connectivity, packaging and control requirements.
3. Align noise/fidelity definitions, timing, physical versus logical qubit counts, parallelism and assumed calibration.
4. Evaluate bottlenecks and sensitivity with the appropriate validated models rather than comparing isolated headline numbers.
5. Preserve a Pareto comparison and identify the experiment or model that can discriminate unresolved architectural choices.

## Checks and failure handling

- A better isolated device metric does not imply a better processor or fault-tolerant architecture.
- Source coverage does not justify complete trapped-ion/neutral-atom device design.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Assumption-matched architecture comparison, bottlenecks, uncertainty and next decision. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
