---
name: sa-de-verify-delivery-semantics
description: "Use when you need to determine which exactly-once at-least-once or at-most-once claims the whole pipeline supports."
---

# Verify end-to-end delivery semantics

## Inputs and scope

Source, processors, sink, checkpoints, transactions and external side effects. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define exactly which observable effect and failure model the delivery claim concerns.
2. Trace commit/replay boundaries through every stage and identify nontransactional effects.
3. Prove or demonstrate idempotent sink behavior and compatible checkpoint transactions where applicable.
4. Inject failures at acknowledgment, checkpoint, sink and rebalance boundaries.
5. Report the weakest end-to-end guarantee rather than inheriting one component marketing label.

## Checks and failure handling

- Exactly-once within one engine does not extend automatically to an unrelated database or API.
- No duplicate rows observed in a small run is not a universal guarantee.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A delivery-semantics argument, fault matrix and scoped guarantee. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
