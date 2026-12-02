---
name: sa-cc-form-falsifiable-conjectures
description: "Use when you need to turn an informal performance or hardness question into precise competing statements."
---

# Form falsifiable complexity conjectures

## Inputs and scope

Problem definition, observed behavior, known results and any intended theorem. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Write a statement with explicit domains, promises, encoding, cost model and quantifier order.
2. Distinguish O, Omega, Theta, worst-case, expected, amortized and conditional claims; identify what would refute each.
3. Derive easy boundary cases and construct families that stress the key mechanism.
4. Separate a candidate upper bound from a conjectured matching lower bound.
5. Rank conjectures by scientific value and tractable proof obligations, then select one and prerecord the revision rule.

## Checks and failure handling

- A failed proof attempt does not refute a conjecture.
- Finite tests cannot settle an unrestricted asymptotic statement.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A conjecture card with exact statements, counterexample criteria, assumptions and first decisive experiment or lemma. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
