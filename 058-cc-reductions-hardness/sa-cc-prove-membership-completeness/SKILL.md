---
name: sa-cc-prove-membership-completeness
description: "Use when you need to separate and establish the obligations needed for a complexity-class completeness result."
---

# Prove class membership and completeness

## Inputs and scope

Problem, encoding, candidate class and known complete source. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the language or promise problem and its machine/verification model.
2. Prove membership with an explicit algorithm or verifier and the required resource bound.
3. For certificate classes, bound witness length and checking time relative to encoded input length.
4. Prove hardness under the stated reduction type and inspect direction, promises and representation growth.
5. Combine only compatible membership and hardness statements and state conditional consequences separately.

## Checks and failure handling

- NP-hardness alone does not establish NP-completeness.
- A verifier with unbounded witness length does not prove NP membership.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A membership/hardness obligation ledger and a complete theorem or precisely scoped partial result. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
