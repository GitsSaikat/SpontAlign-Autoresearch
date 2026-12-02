---
name: sa-cc-run-koat-analysis
description: "Use when you need to obtain and interpret automated runtime bounds for a supported integer transition system."
---

# Run scoped KoAT complexity analysis

## Inputs and scope

Transition model, semantic/cost contract, resource caps and KoAT installation. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the installed version and command help; validate the input format before choosing analysis options.
2. Check costs are nonnegative on their guards and confirm supported branching and recursion features against this version.
3. Run a tiny calibration input, then the study input under explicit time and memory limits.
4. Preserve full command, input hash, stdout, stderr, status and proof output when supported.
5. Interpret the bound only for the encoded model, compare with a hand bound, and classify timeout or unknown separately.

## Checks and failure handling

- This snapshot ignores lower cost annotations; do not report them as verified lower bounds.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A KoAT run record, scoped upper-bound claim and source-to-model adequacy status. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
