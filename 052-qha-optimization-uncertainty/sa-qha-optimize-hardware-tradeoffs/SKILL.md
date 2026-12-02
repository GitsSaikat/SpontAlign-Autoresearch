---
name: sa-qha-optimize-hardware-tradeoffs
description: "Use when you need to search device parameters under physical constraints and competing scientific objectives."
---

# Optimize hardware tradeoffs

## Inputs and scope

Objectives, baseline, feasible design domain, model validity flags, and compute budget. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define task-relevant objectives and constraints for coupling, leakage, coherence, fabrication and resources.
2. Verify evaluator limits, rejection behavior and numerical convergence before search.
3. Use a bounded search with explicit candidate selection and equal comparator tuning budgets.
4. Preserve a Pareto set and uncertainty rather than collapsing uncalibrated objectives into an arbitrary best score.
5. Freeze candidates and confirm under stricter models, process perturbations and independent conditions.

## Checks and failure handling

- An optimizer can exploit nonphysical or unconverged parameter regions.
- A nominal gain is not robust improvement when uncertainty overwhelms the effect.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Search protocol, candidate lineage, Pareto/uncertainty evidence and confirmed-or-inconclusive designs. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
