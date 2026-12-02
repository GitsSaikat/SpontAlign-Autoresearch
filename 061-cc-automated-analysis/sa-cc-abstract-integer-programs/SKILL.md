---
name: sa-cc-abstract-integer-programs
description: "Use when you need to construct a sound integer transition model for automated cost analysis."
---

# Abstract programs into integer transitions

## Inputs and scope

Program, language semantics, desired resource and candidate translation. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define state variables, entry conditions, guards and updates; specify nondeterministic choices.
2. Translate loops, branches and arithmetic while recording any abstraction of arrays, heap, overflow or calls.
3. Prove or justify a simulation relation and nonnegative transition cost that overapproximates the intended resource.
4. Check representative tiny traces and unreachable guards; ensure abstraction does not remove expensive executions.
5. Emit the supported KoAT format and preserve mapping from source operations to analysis transitions.

## Checks and failure handling

- Integer arithmetic is not machine overflow arithmetic.
- An overapproximation useful for upper bounds may be unsuitable for lower bounds.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A transition-system artifact with simulation obligations, cost mapping and supported-feature audit. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
