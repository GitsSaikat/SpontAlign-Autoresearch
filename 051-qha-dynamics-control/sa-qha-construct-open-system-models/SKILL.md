---
name: sa-qha-construct-open-system-models
description: "Use when you need to build traceable quantum dynamics models for device-level investigations."
---

# Construct open-system hardware models

## Inputs and scope

Hamiltonian, initial states, collapse/noise operators, bath assumptions, units and observable. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Derive the dynamics approximation and distinguish closed, Lindblad/Markovian, non-Markovian and stochastic models.
2. Specify hbar/frequency/time conventions and avoid double-counting loss already included in an effective model.
3. Verify Hermiticity, normalization, trace/positivity, rate dimensions and analytic zero-drive/decay limits.
4. Converge Hilbert cutoff and solver time/tolerance controls with the final observable.
5. Compare alternatives against independent evidence and report regimes where bath or reduction assumptions fail.

## Checks and failure handling

- A solver returning a density matrix does not validate the physical master equation.
- A collapse coefficient is often sqrt(rate), not rate; check the chosen convention.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Dynamics derivation, invariants/limits, actual solver evidence and physical validity range. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
