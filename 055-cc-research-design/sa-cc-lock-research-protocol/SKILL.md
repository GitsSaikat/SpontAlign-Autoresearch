---
name: sa-cc-lock-research-protocol
description: "Use when you need to make proof search and complexity experiments reproducible without repeated researcher instructions."
---

# Lock a complexity study protocol

## Inputs and scope

Question, candidate methods, existing results and compute constraints. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Fix theorem statements or empirical estimands, eligible instances, encodings and resource conventions.
2. Record tool commits, proof libraries, dependencies, commands, hardware and trusted assumptions.
3. Set time and memory caps, retry rules, stopping criteria and handling of unknown, timeout, malformed input and failed proofs.
4. Separate exploratory conjecture selection from independent confirmation; freeze comparison criteria before examining confirmation outcomes.
5. Hash inputs and protocol, execute only authorized work, and append amendments without replacing earlier records.

## Checks and failure handling

- Never silently weaken a theorem after observing a failed proof.
- A timeout is an analysis outcome, not a lower-bound certificate.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A versioned protocol and execution plan with explicit success, refutation, inconclusive and blocked states. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
