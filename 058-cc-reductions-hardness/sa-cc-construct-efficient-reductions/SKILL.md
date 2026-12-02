---
name: sa-cc-construct-efficient-reductions
description: "Use when you need to prove an efficient reduction with correct direction, encoding, and resource overhead."
---

# Construct efficient reductions

## Inputs and scope

Source and target problems, reduction type, known theorem and intended transfer. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Write the desired implication and choose many-one, Turing, randomized or another justified reduction.
2. Construct the mapping or oracle algorithm on all valid source instances.
3. Prove both directions of answer preservation and handle promise violations explicitly.
4. Bound translation runtime, target size, number of calls and relevant parameters in encoded lengths.
5. Compose with the known theorem in the correct direction and test tiny yes/no and edge instances.

## Checks and failure handling

- To show target hardness, reduce a known hard source to the target.
- A correct but exponentially expanding mapping does not establish polynomial-time hardness.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A reduction theorem with correctness, size, resource and assumption proofs. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
