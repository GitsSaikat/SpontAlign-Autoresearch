---
name: sa-mlt-search-structured-counterexamples
description: "Use when you need to challenge a proposed learning theorem with valid adversarial mathematical constructions."
---

# Search structured ML counterexamples

## Inputs and scope

Exact conjecture, assumption domain, candidate mechanisms and finite search budget. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Negate the statement with its quantifiers and identify which witness would refute it.
2. Search boundary distributions, low-dimensional models, degenerate spectra, heavy tails and dependent observations.
3. Use exact algebra or independently validated constructions before relying on floating-point examples.
4. Minimize each witness while proving that all theorem assumptions still hold.
5. Generalize a witness family where needed for asymptotic claims and revise the conjecture explicitly.

## Checks and failure handling

- An invalid witness does not refute a theorem.
- Failure to find a counterexample does not prove the statement.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A validated witness or bounded search record and its precise implication for the claim. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
