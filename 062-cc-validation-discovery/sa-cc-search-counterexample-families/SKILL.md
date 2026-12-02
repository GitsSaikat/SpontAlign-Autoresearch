---
name: sa-cc-search-counterexample-families
description: "Use when you need to falsify candidate bounds or identify missing hypotheses using adversarial structured instances."
---

# Search complexity counterexample families

## Inputs and scope

Conjecture, executable model or formula, valid-instance constraints and bounded search resources. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Derive necessary consequences of the bound and identify mechanisms most likely to violate them.
2. Generate structured families targeting encoding growth, rare branches, resets, degenerate parameters and promise boundaries.
3. Compute exact small-case costs or independently check witnesses while retaining seeds and all tested cases.
4. Minimize a violating instance and establish whether it refutes a universal claim or only a finite proposed inequality.
5. Generalize toward a proof family and revise the conjecture explicitly.

## Checks and failure handling

- One finite example cannot refute Big O unless it defeats specified constants or extends to an unbounded violating family.
- An invalid instance refutes no theorem restricted to valid inputs.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A reproducible witness or search record, validity check and asymptotic significance assessment. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Finite exact-record bound checker](scripts/check_cost_records.py): run `python scripts/check_cost_records.py templates/cost-records.json` from this skill folder. The template deliberately includes a violation of the specified quadratic inequality; it does not refute the Big O class. Accept only exact integer costs/sizes and rational coefficients. This helper checks supplied records; validate their size and cost semantics separately.
