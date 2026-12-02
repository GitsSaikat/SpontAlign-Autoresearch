---
name: sa-qkd-lock-study-protocol
description: "Use when you need to prespecify a fair QKD comparison with explicit security and resource definitions."
---

# Lock a QKD study protocol

## Inputs and scope

Question, protocol family, comparators, available block sizes, data provenance, and budget. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the estimand: bits per emitted pulse, sifted event, accepted block, second, or net delivered secret bit.
2. Freeze source/channel/detector models, permitted side information, sifting, authentication, and proof assumptions.
3. Allocate data for calibration, tuning, parameter estimation, key generation, and confirmation without reusing secret bits as public test data.
4. Specify failure budgets, abort policy, independent unit, interval/optimization method, and treatment of all discards.
5. Freeze search space, seeds, stopping, resource limits, and final claim gate before execution; hash the protocol and save amendments separately.

## Checks and failure handling

- Accepted-block rate without abort probability can conceal poor unconditional yield.
- A simulation seed is reproducibility metadata, not cryptographic randomness.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Versioned protocol and analysis lock with units, assumptions, budgets, aborts, and comparison criteria. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
