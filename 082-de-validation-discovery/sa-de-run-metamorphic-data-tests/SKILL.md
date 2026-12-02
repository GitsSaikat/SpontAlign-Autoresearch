---
name: sa-de-run-metamorphic-data-tests
description: "Use when you need to validate invariants when exact large-output answers are unavailable."
---

# Run metamorphic pipeline tests

## Inputs and scope

Semantic contract, transformations and valid input perturbations. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Derive relations such as permutation invariance, replay idempotence, conservation or partition/full equivalence from the intended semantics.
2. State preconditions; order-sensitive or nonassociative operations require different relations.
3. Generate bounded perturbations and compare outputs using justified canonicalization/tolerances.
4. Challenge duplicate, empty, split/merge and boundary cases.
5. Minimize violations and distinguish invalid test assumptions from pipeline defects.

## Checks and failure handling

- An invariant that ignores legitimate corrections is an invalid test.
- Floating-point aggregation is not exactly associative.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A justified metamorphic suite and recorded counterexamples. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
