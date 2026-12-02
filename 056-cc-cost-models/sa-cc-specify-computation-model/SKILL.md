---
name: sa-cc-specify-computation-model
description: "Use when you need to make the machine semantics and resource measure explicit before deriving a complexity claim."
---

# Specify a computation model

## Inputs and scope

Algorithm or language, intended theorem, input representation and target resource. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Select a model such as Turing machine, bit-cost RAM, restricted unit-cost RAM, lambda calculus or integer transition system, and justify it.
2. Define states, transitions, termination or acceptance, nondeterminism and charged operations.
3. Specify input length and resource as a function of encoded instances; include setup, output and arithmetic costs.
4. Prove or identify the simulation theorem needed to transfer claims to another model, including overhead.
5. Check small executions and state precisely which conclusions remain model-specific.

## Checks and failure handling

- Unbounded-integer unit-cost arithmetic can conceal exponential bit costs.
- Termination alone supplies no useful asymptotic rate.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A computation-model contract and explicit transfer obligations. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
