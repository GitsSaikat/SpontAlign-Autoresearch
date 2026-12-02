---
name: sa-cc-analyze-parameterized-complexity
description: "Use when you need to study which structural parameters explain tractability and which claims require parameterized reductions."
---

# Analyze parameterized complexity

## Inputs and scope

Problem, structural parameters, candidate algorithm and relevant literature. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define parameter k and encoded input length n independently.
2. Derive a bound that distinguishes f(k) times n to a fixed constant from n to a k-dependent exponent.
3. Check parameter computation, preprocessing and output-size costs.
4. Explore structural restrictions and adversarial families with fixed k and growing n.
5. Use the correct parameterized reduction and external primary theory for hardness; label unformalized components explicitly.

## Checks and failure handling

- XP does not imply fixed-parameter tractability.
- Classical NP-hardness does not by itself prove parameterized intractability.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A parameterized bound, FPT/XP classification and scoped hardness or open-obligation record. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
