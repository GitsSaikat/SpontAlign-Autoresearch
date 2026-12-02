---
name: sa-qha-extract-quantum-hamiltonians
description: "Use when you need to convert electromagnetic modes into a validated superconducting Hamiltonian."
---

# Extract quantum models from fields

## Inputs and scope

Versioned field integrals/eigenmodes, junction parameters, participation signs, and quantization convention. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Audit the provenance, normalization, mode labels, junction definitions, and Hz/GHz/angular units of imported fields.
2. Validate participation/energy accounting and signed zero-point phases against independent small-circuit limits.
3. Use supported pyEPR analysis or a verified adapter; distinguish saved/synthetic inputs from a live EM solve.
4. Converge cosine/Fock truncations and compare perturbative Kerr estimates with numerical diagonalization where applicable.
5. Propagate field/material/numerical uncertainty and reconcile frequencies, anharmonicities and couplings with an independent model.

6. When the task uses the supplied photonics/optics methods, read [the documented extension](references/photonics-documented-scope.md) and [scientific extension](references/photonics-extension.md). Preserve the original scope, match physical conventions and use the selected definitions for a small discriminating check before scaling or claiming confirmation.

## Checks and failure handling

- Generic solver output is not automatically a tested pyEPR integration.
- EPR participation fractions, signs and zero-point normalization are not interchangeable conventions.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Field-to-Hamiltonian contract, actual extraction evidence, convergence/parity checks, and uncertainties. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)

- [Photonics source excerpts](references/photonics-source-excerpts.json)
- [Photonics source-use record](references/photonics-source-use.json)
- [Photonics documented definitions](references/photonics-documented-definitions.json)
- [Photonics source attribution](references/photonics-source-attribution.json)
