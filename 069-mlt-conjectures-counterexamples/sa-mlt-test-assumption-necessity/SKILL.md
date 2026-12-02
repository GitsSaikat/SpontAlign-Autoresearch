---
name: sa-mlt-test-assumption-necessity
description: "Use when you need to identify which hypotheses and constants are necessary for a proposed ML theorem."
---

# Test assumption necessity and sharpness

## Inputs and scope

Theorem, proof, assumption list, constants and relevant example families. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Remove or weaken one hypothesis while preserving all others.
2. Derive separating examples or an alternative proof under the weaker condition.
3. For constants, search equality cases and parameterized families rather than isolated favorable values.
4. Distinguish a proof artifact from a necessary mathematical restriction.
5. Produce an assumption hierarchy and state which improvements remain conjectural.

## Checks and failure handling

- Failure of the existing proof does not establish necessity.
- Numerical near-equality is evidence for a candidate sharp example, not an exact optimality proof.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An assumption/sharpness map with validated counterexamples and revised theorem candidates. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
