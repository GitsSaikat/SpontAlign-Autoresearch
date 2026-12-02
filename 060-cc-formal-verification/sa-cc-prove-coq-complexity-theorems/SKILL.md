---
name: sa-cc-prove-coq-complexity-theorems
description: "Use when you need to reuse the complexity library definitions to establish computability, reductions, or class results."
---

# Prove Coq complexity theorems

## Inputs and scope

Precise theorem, library commit, encoding and available Coq dependencies. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the pinned library definitions of polynomial computability, encodability and the relevant class rather than substituting informal meanings.
2. Match the theorem to its lambda-calculus or Turing-machine model and establish representation hypotheses.
3. Build small encoding and cost lemmas, then assemble efficient reductions or verification arguments.
4. Compile all imported dependencies under the required Coq version and retain logs.
5. Inspect assumptions and theorem quantifiers, then report which intended mathematical obligations lie outside the checked statement.

## Checks and failure handling

- Historical dependency requirements must be verified from the supplied commit.
- Admitted lemmas or imported axioms must not be described as proved results.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A replayable Coq proof package, exact library definitions used and assumption audit. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
