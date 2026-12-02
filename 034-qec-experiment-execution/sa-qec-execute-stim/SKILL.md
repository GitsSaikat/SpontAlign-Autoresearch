---
name: sa-qec-execute-stim
description: "Use when you need to implement stabilizer-circuit sampling while preserving detector and logical semantics."
---

# Execute verified Stim experiments

## Inputs and scope

Circuit/check specification, installed Stim release, noise regime, observables, seeds, and sampling limits. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Verify supported Clifford operations, reset/measurement/noise instructions, and API availability before constructing the experiment.
2. Run noiseless determinism and single-fault tests on circuit detectors and observables.
3. Sample detection events and true logical observables separately; retain seeds, circuit hash, and measurement conventions.
4. Check conversion/bit packing, batch boundaries, and decoder input ordering on a small asymmetric case.
5. Save raw or reproducibly regenerable samples and report simulator regime and limits, not generic quantum-state capability.

## Checks and failure handling

- Development documentation may describe unreleased behavior; inspect the installed version.
- Stabilizer simulation cannot be assumed faithful for arbitrary coherent, leakage, or non-Clifford errors.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Circuit/sampling recipe, detector/logical checks, sample manifest, and capability boundaries. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
