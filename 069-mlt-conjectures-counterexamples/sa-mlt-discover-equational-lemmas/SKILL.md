---
name: sa-mlt-discover-equational-lemmas
description: "Use when you need to use executable algebraic exploration to propose useful intermediate identities."
---

# Discover equational candidate lemmas

## Inputs and scope

Typed operations, semantic domain, known identities and target proof bottleneck. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose a small typed signature whose operations correspond to the mathematical objects.
2. Use QuickSpec when compatible executable Haskell functions exist, or bounded exact enumeration otherwise.
3. Record testing generators, term-size limits, semantics and discovered equations.
4. Remove duplicates and identities explained by existing lemmas; rank remaining candidates by proof usefulness.
5. Search larger/adversarial domains and prove retained equations in the intended mathematical semantics.

## Checks and failure handling

- QuickSpec prints tested candidate laws, not universally proved theorems.
- Machine Int overflow semantics differ from mathematical integers.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A candidate-lemma inventory with tests, counterexamples and proof obligations. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
