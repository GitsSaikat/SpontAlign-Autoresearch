---
name: sa-qha-codesign-connectivity-spectra
description: "Use when you need to study interaction graphs, frequency allocation and collision/leakage tradeoffs."
---

# Co-design connectivity and spectra

## Inputs and scope

Qubit/coupler graph, device spectra, control/readout requirements, process uncertainty and task. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify required interactions, simultaneous operations and constraints on frequency/coupling allocation.
2. Construct a physical multilevel model and identify spectator resonances, ZZ, readout and package-mode collisions.
3. Validate small subgraphs and compare graph/design choices at matched resources and operating assumptions.
4. Stress correlated frequency variation and calibration drift rather than only nominal points.
5. Confirm a frozen allocation on larger/held-out subgraphs or independent models and state remaining validated scope.

## Checks and failure handling

- A graph edge does not establish a physical high-fidelity gate.
- Pairwise checks may miss multiqubit or simultaneous-drive collisions.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Graph-to-physical model, collision diagnostics, robust allocation and scaling limits. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
