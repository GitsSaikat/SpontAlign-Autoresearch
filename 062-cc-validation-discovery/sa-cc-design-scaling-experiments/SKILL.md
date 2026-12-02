---
name: sa-cc-design-scaling-experiments
description: "Use when you need to measure computational scaling without confusing finite runtime observations with asymptotic proofs."
---

# Design empirical scaling experiments

## Inputs and scope

Implementation, instance generator, proposed mechanisms, hardware and compute budget. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Fix encoding, measured resource, input families, independent experimental unit and intended empirical comparison.
2. Cover multiple sizes and adversarial structures, retaining seeds and distribution definitions.
3. Control warmup, compilation, caching, parallelism, system load and failure handling where relevant.
4. Compare plausible growth models with uncertainty and held-out sizes; report censoring for timed-out runs.
5. Interpret finite-range trends as evidence about implementations and use anomalies to propose proof obligations or counterfamilies.

## Checks and failure handling

- A log-log slope fit does not prove asymptotic complexity.
- Repeated timings of one instance do not establish variation across independent inputs.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A scaling protocol and empirical report with raw records, uncertainty, censored cases and scoped conclusions. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
