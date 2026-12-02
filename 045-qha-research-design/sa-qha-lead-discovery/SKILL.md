---
name: sa-qha-lead-discovery
description: "Use when you need to carry a broad quantum-hardware question through a bounded scientific cycle."
---

# Lead quantum hardware discovery

## Inputs and scope

Scientific aim, device family, existing evidence/designs, permitted compute and data; infer routine choices. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover actual state and define the target as a physical mechanism, device, layout, control model, or architecture decision.
2. Construct competing explanations including discretization, changed conventions, model omission, fitting ambiguity, and a genuine physical mechanism. State discriminating predictions.
3. Select the smallest informative study and lock geometry/materials, Hamiltonian, observable, boundary conditions, comparison, tolerances, and resources before execution.
4. Route by public skill name to relevant device and shared scientific tasks. Check analytic limits and tiny independent models before solver sweeps.
5. Execute within budget, preserve all candidates and failed checks, and challenge favorable outcomes with convergence, sensitivity, and causal ablations.
6. Reconcile evidence with the literature and choose fresh confirmation, a revised mechanism, or a justified stop. Deliver a replayable handoff and scoped claims.

## Checks and failure handling

- An optimized simulator output is not proof of fabricated-device improvement.
- Autonomous discovery is a workflow objective and requires evidence of mechanism, validity, and novelty.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Hypothesis ledger, locked protocol, actual calculations, counterevidence, uncertainty, resource record, and next decision. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Hardware specialist task routing](references/skill-routing.md)
- [Independent tiny physical references](scripts/hardware_reference.py)
- [Bounded transmon validity/convergence pilot](scripts/run_transmon_pilot.py)
- [Optional backend convention checks](scripts/check_hardware_backends.py)
