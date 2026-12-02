---
name: sa-qha-engineer-couplers-modes
description: "Use when you need to study superconducting coupling, avoided crossings, and interaction mechanisms."
---

# Engineer couplers and mode structure

## Inputs and scope

Coupled circuit/resonator model, target interaction, operating window, and control assumptions. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define bare and dressed modes, coupling operators, sign convention, and target effective interaction.
2. Check uncoupled and exactly soluble small limits before fitting an effective Hamiltonian.
3. Track states through resonance/avoided crossings using overlaps and observables, with subspace tracking at degeneracy.
4. Compare direct/coupler-mediated interactions, leakage and unwanted ZZ/cross-Kerr at matched resources.
5. Test sensitivity to fabrication/bias variation and confirm the proposed mechanism outside the selected optimum.

## Checks and failure handling

- An avoided-crossing gap equals twice a particular coupling only under the applicable two-mode model.
- Rotating-wave/dispersive reductions can fail near resonance or higher-level collisions.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Interaction model, state-tracking diagnostics, valid approximation region, and mechanism comparison. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
