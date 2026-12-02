---
name: sa-cc-run-aprove-analysis
description: "Use when you need to use a verified AProVE configuration to investigate termination or program complexity."
---

# Run scoped AProVE analysis

## Inputs and scope

Program representation, exact goal, AProVE availability and resource budget. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Distinguish termination from upper- or lower-complexity analysis and inspect actual frontend support.
2. Pin release and backend dependencies, inspect help, and choose only flags supported by that build.
3. Run a known tiny case before the target and enforce a timeout.
4. Preserve transformation/proof reports, final result, command, exit status and all backend provenance.
5. Check the result applies to the intended semantics and resource; distinguish a tool-reported argument from an independently checked certificate.

## Checks and failure handling

- YES for termination is not a complexity bound.
- MAYBE, unknown and timeout do not establish nontermination or hardness.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A reproducible AProVE report with exact goal, frontend assumptions, proof status and unresolved obligations. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
