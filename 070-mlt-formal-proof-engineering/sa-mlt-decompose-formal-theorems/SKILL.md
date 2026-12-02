---
name: sa-mlt-decompose-formal-theorems
description: "Use when you need to translate an informal theorem into a faithful formal statement and manageable proof obligations."
---

# Decompose and formalize learning theorems

## Inputs and scope

Exact informal statement, mathematical model, existing lemmas and selected assistant. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define types, domains, distributions, norms, parameters and exceptional cases explicitly.
2. Translate quantifiers, asymptotic/confidence statements and extended-real conventions before writing proof tactics.
3. Compare the formal statement with the original using examples and a semantic-adequacy checklist.
4. Split the proof into named reusable lemmas with exact dependencies and statuses.
5. Compile the statement and smallest lemmas; flag placeholders and assumptions rather than treating skeleton compilation as completion.

## Checks and failure handling

- A proved encoding of a weaker statement is not a proof of the original claim.
- Existence, measurability and integrability obligations must not disappear during translation.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A formal theorem skeleton, semantic correspondence and dependency graph with honest statuses. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
