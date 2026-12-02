---
name: sa-cc-design-amortized-potentials
description: "Use when you need to explain and prove aggregate operation costs through a potential or accounting invariant."
---

# Design amortized potential proofs

## Inputs and scope

Data structure operations, valid states, sequence restrictions and actual costs. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify the operation sequence and state invariant; separate single-operation worst case from amortized cost.
2. Propose a potential that measures deferred work and check lower boundedness on reachable states.
3. Prove each operation satisfies its amortized inequality with the correct sign.
4. Telescope across the sequence, retaining initial and final potential terms.
5. Test expensive operations after adversarial prefixes and refine the potential when a local inequality fails.

## Checks and failure handling

- Amortized is not average-case over random inputs.
- A large initial potential must be charged or made explicit.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A potential function, local inequalities, sequence theorem and adversarial trace. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
