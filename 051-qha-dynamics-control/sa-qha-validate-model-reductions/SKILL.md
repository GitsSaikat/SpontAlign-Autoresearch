---
name: sa-qha-validate-model-reductions
description: "Use when you need to check effective Hamiltonian, mode truncation and surrogate reductions against retained physics."
---

# Validate reduced hardware models

## Inputs and scope

Full/reference model, proposed retained subspace, parameter regime and decision observable. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the physical scale separation and the quantity the reduced model must preserve.
2. Derive projection/elimination assumptions and identify omitted modes, memory and couplings.
3. Compare spectra, matrix elements, dynamics and leakage with a larger or independent model on a locked test set.
4. Probe near breakdown conditions such as resonance, strong drive or weak confinement.
5. Retain the reduction only within an evidenced domain and propagate residual model discrepancy into architecture decisions.

## Checks and failure handling

- Good eigenvalue agreement alone does not guarantee good driven dynamics.
- A surrogate evaluated outside its training/physics domain is an extrapolation claim.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Reduction derivation, parity/error tests, valid domain and remaining discrepancy. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
