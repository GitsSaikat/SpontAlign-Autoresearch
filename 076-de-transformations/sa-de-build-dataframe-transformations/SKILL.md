---
name: sa-de-build-dataframe-transformations
description: "Use when you need to implement research transformations with explicit invariants and backend behavior."
---

# Build semantics-preserving DataFrame transformations

## Inputs and scope

Input contract, transformation specification, selected engine and reference cases. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Express transformations as operations on defined observational units and column meanings.
2. Choose Polars/pandas operations with explicit ordering, type and null policies.
3. Preserve lineage and intermediate row-count/cardinality checks at semantic boundaries.
4. Compare tiny outputs against a simple independent implementation.
5. Scale only after equivalence and edge cases pass, retaining failures and exclusions.

## Checks and failure handling

- Vectorized code can still compute the wrong scientific transformation.
- Output row order must not be treated as stable unless specified.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A tested transformation, reference fixture and invariants. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
