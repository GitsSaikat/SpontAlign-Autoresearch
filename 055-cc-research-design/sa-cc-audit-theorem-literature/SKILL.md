---
name: sa-cc-audit-theorem-literature
description: "Use when you need to establish the exact relationship between a proposed complexity result and prior work."
---

# Audit complexity literature and novelty

## Inputs and scope

Candidate claim, bibliography, source files and known proof dependencies. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Normalize every compared result by computation model, encoding, uniformity, resource and assumptions.
2. Read primary theorem statements and proof scope; record version and exact citation rather than inferring from titles.
3. Build an implication map separating equivalent statements, stronger assumptions, restricted families and incomparable bounds.
4. Identify known barriers and check whether the proposed method uses an assumption that triggers one; select the proof techniques and statements present in the bundled references.
5. Revise the novelty claim and choose the smallest unresolved obligation with a concrete route to evidence.

## Checks and failure handling

- Tool manuals are not a literature survey.
- A change of notation or machine model without a substantive theorem is not established novelty.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A verified theorem comparison and dependency ledger with unresolved references explicitly marked. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
