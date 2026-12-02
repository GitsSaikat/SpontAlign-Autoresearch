---
name: sa-cc-formalize-asymptotic-statements
description: "Use when you need to express and manipulate complexity bounds with correct domains, limits, and side conditions."
---

# Formalize asymptotic statements

## Inputs and scope

Cost functions, parameter domains, eventual constraints and desired comparison. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose the relevant limit or filter; state eventual nonnegativity and admissible parameter relations.
2. Write O, little-o, Omega or Theta with explicit constants and thresholds, avoiding an unbound hidden parameter.
3. Prove closure and comparison lemmas using the installed mathlib definitions where suitable.
4. Check zero denominators, logarithm domains, floors, ceilings and small inputs before simplifying.
5. Translate the formal statement back into a readable theorem and verify that every intended parameter remains quantified.

## Checks and failure handling

- A one-variable limit does not automatically prove a uniform multivariable bound.
- Upper and lower bounds must use compatible models and domains before concluding Theta.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A precise asymptotic statement, side-condition ledger and checked lemmas or clearly marked proof plan. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
