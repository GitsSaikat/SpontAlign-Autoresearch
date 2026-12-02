---
name: sa-qec-run-sinter-studies
description: "Use when you need to collect resumable QEC Monte Carlo results with explicit task identity and sampling semantics."
---

# Run bounded Sinter studies

## Inputs and scope

Verified circuits/decoders, task grid, stopping policy, worker/memory limit, and result destination. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Create stable task metadata including code, distance, rounds, physical noise, decoder configuration, and rate units.
2. Verify every task/model before parallel execution and freeze fixed-shot versus target-error stopping.
3. Use bounded workers/batches with checkpointed CSV records; run process-spawn code behind a main guard.
4. Reconcile task identities and existing data before resume, avoiding duplicate counting or metadata collisions.
5. Report failures, discards, shots, elapsed time, intervals, and incomplete tasks; retain raw CSV rather than only plots.

## Checks and failure handling

- Worker count does not determine scientific sample size.
- Target-error or adaptive collection must use appropriate uncertainty reporting, and resumed records must refer to the same scientific task.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Sinter task/collection recipe, durable CSV, reconciliation record, and complete uncertainty-aware results. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
