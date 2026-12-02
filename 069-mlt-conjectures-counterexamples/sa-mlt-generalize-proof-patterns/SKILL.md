---
name: sa-mlt-generalize-proof-patterns
description: "Use when you need to turn a special-case proof into a justified reusable mathematical lemma."
---

# Generalize successful proof patterns

## Inputs and scope

Completed special case, dependency graph and intended broader statement. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify which constants, dimensions, distributions and algebraic properties the proof actually uses.
2. Replace one concrete feature at a time with an explicit abstraction.
3. Track new obligations and test degenerate or adversarial instances after each change.
4. Search existing library statements to avoid rediscovering a more general theorem.
5. Prove the generalized statement or retain a precise counterexample explaining the abstraction boundary.

## Checks and failure handling

- A successful finite-dimensional proof can rely on compactness unavailable in infinite dimensions.
- Similar tactic traces do not establish the same mathematical hypotheses.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A generalized lemma or obstruction with a minimal assumption set. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
