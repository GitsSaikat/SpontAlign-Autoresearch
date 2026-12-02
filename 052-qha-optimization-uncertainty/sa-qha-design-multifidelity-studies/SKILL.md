---
name: sa-qha-design-multifidelity-studies
description: "Use when you need to combine analytic, reduced, field and experimental models without hiding their discrepancies."
---

# Design multifidelity hardware studies

## Inputs and scope

Model hierarchy, shared observables/parameters, evaluation costs and available validation evidence. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map parameter/unit/observable correspondences and the physics omitted at each fidelity.
2. Use analytic/tiny models to reject impossible candidates and locate informative high-fidelity evaluations.
3. Compare models on a shared locked set and quantify discrepancies, including failures of ranking.
4. Allocate a bounded adaptive evaluation budget without treating a surrogate optimum as final evidence.
5. Confirm the selected design with the required independent fidelity and keep measured evidence distinct from simulated agreement.

## Checks and failure handling

- Agreement between models sharing assumptions is not independent experimental validation.
- A cheap surrogate can invert design rankings near a physical regime boundary.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Model hierarchy, interface/discrepancy evidence, budget allocation and independently confirmed decision. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
