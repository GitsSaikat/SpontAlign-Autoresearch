---
name: sa-qha-quantize-superconducting-circuits
description: "Use when you need to construct and validate a Hamiltonian from a superconducting circuit topology."
---

# Quantize superconducting circuits

## Inputs and scope

Circuit graph, capacitances/inductances/junctions, grounding, fluxes/charges, and target states. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define independent coordinates, grounding, loop orientation, and the capacitance/inductance conventions.
2. Derive or independently audit the Hamiltonian and flux distribution before expressing it in scqubits or SQcircuit.
3. Check Hermiticity, parameter units, redundant/free modes, symmetries, and known LC/transmon limits.
4. Converge charge/Fock/grid truncations for the actual transition and matrix elements of interest.
5. Track physical states across parameter changes and report the range where approximations and mode reductions remain valid.

## Checks and failure handling

- GHz energy divided by h differs from angular-frequency energy divided by hbar.
- Basis convergence must cover observables and eigenvectors, not only one low energy.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Topology-to-Hamiltonian derivation, conventions, convergence evidence, and validated observables. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
