---
name: sa-qha-analyze-charge-transport
description: "Use when you need to study charge stability, tunneling, and many-body effects with a justified transport model."
---

# Analyze quantum-dot charge and transport

## Inputs and scope

Confinement states, contacts/gates, interactions, temperature, and transport regime. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define particle number, Coulomb interactions, lever arms, tunnel couplings and reservoir chemical potentials.
2. Choose sequential-tunneling/master-equation or NEGF assumptions according to the physical regime.
3. Verify noninteracting, zero-bias/equilibrium and simple charge-stability limits with charge/current conservation.
4. Converge basis, energy windows, contacts and occupations; track uncertainty in electrostatic calibration.
5. Compare measured or independently simulated stability/transport signatures to discriminate competing mechanisms.

## Checks and failure handling

- A sequential-tunneling approximation can fail outside weak-coupling conditions.
- A fitted stability diagram need not uniquely identify a microscopic disorder realization.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Transport/regime justification, conservation and convergence evidence, identifiable parameters and predictions. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
