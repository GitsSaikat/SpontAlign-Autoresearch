---
name: sa-cc-prioritize-proof-obligations
description: "Use when you need to choose the next lemma, counterexample search, or experiment that most reduces scientific uncertainty."
---

# Prioritize informative proof obligations

## Inputs and scope

Conjecture graph, failed attempts, available resources and current uncertainties. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Decompose the main claim into semantic, mathematical, encoding and execution obligations.
2. Mark each dependency as proved, assumed, tested, contradicted or missing.
3. Identify alternatives that would change the conclusion, such as hidden input growth or a loose invariant.
4. Prefer a small separating lemma or adversarial family over another large undirected run.
5. Allocate a bounded attempt, retain its outcome, and update the dependency graph and next decision.

## Checks and failure handling

- Convenient automation must not determine the theorem being claimed.
- Shared assumptions make apparently independent checks correlated.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A ranked obligation queue with expected information, cost, dependencies and stopping decisions. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
