---
name: sa-de-verify-independent-data-references
description: "Use when you need to check scientific transformations through a small implementation with different failure modes."
---

# Verify pipelines against independent references

## Inputs and scope

Pipeline specification, tiny adversarial fixtures and expected semantic invariants. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Implement the simplest readable reference from the semantic contract rather than copying optimized code.
2. Cover identity, joins, nulls, time boundaries, corrections and ordering.
3. Compare complete canonical outputs with exact or declared approximate equality.
4. Minimize divergences and locate whether the contract or implementation is wrong.
5. Retain the fixture and reference before scaling or performance claims.

## Checks and failure handling

- Two wrappers over the same engine can share the same bug.
- Matching row counts does not establish matching values or cohort membership.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A differential validation report and minimized semantic regressions. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
