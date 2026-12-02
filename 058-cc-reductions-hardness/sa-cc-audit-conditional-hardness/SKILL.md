---
name: sa-cc-audit-conditional-hardness
description: "Use when you need to derive conditional consequences without presenting conjectures as proved separations."
---

# Audit conditional hardness claims

## Inputs and scope

Candidate hardness result, source assumption, reduction and claimed consequence. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the assumption exactly, including deterministic/randomized variants and quantitative parameters.
2. Track every reduction overhead and target parameter through the implication.
3. Derive the hypothetical source algorithm from a hypothetical faster target algorithm.
4. Check exponent losses, logarithmic factors, preprocessing and promise restrictions.
5. Present the result as a conditional theorem and identify which assumption would fail if the target improvement existed.

## Checks and failure handling

- NP-hardness alone does not prove a specified exponential runtime lower bound.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A conditional implication with a quantitative reduction chain and clearly identified external assumptions. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
