---
name: sa-cc-diagnose-analysis-failures
description: "Use when you need to turn unknown results or loose bounds into informative semantic or mathematical questions."
---

# Diagnose automated analysis failures

## Inputs and scope

Input program/model, analyzer logs, claimed bound and bounded retry budget. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Classify failure as parsing, unsupported feature, missing dependency, resource exhaustion, abstraction weakness or proof-search outcome.
2. Minimize a reproducer while preserving the failing property and original artifacts.
3. Examine invariants, size bounds, ranking functions and control-flow precision without changing the intended semantics.
4. Change one justified modeling or strategy choice per retry and retain every outcome.
5. Stop within budget and deliver a concrete required lemma, supported subcase or next experiment rather than a fabricated bound.

## Checks and failure handling

- Changing a guard or dropping a branch to obtain a proof changes the problem unless independently justified.
- More time is not a scientific explanation of the failure.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A minimized case, classified failure, comparison of attempts and next obligation. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
