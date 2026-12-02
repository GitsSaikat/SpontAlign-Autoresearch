---
name: sa-cc-analyze-randomized-costs
description: "Use when you need to derive probabilistic guarantees with explicit randomness, stopping, and adversarial assumptions."
---

# Analyze randomized runtime and error

## Inputs and scope

Randomized algorithm, input model, probability space and intended cost/error guarantee. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify whether randomness is internal, input-generated or adversarially adaptive.
2. Distinguish Las Vegas from Monte Carlo behavior and fix worst-case, expected or high-probability resource claims.
3. Derive recurrences or drift bounds with justified integrability, independence and stopping conditions.
4. Track failure probability and amplification costs without conflating error with runtime tails.
5. Construct rare-event and adversarial examples; use simulations only as diagnostic evidence and record any missing probabilistic formal library.

## Checks and failure handling

- Finite expected runtime is not a deterministic time bound.
- An average over a chosen input distribution does not establish worst-case expected complexity.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A probability-and-cost contract, derived guarantee and explicit formalization gaps. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
