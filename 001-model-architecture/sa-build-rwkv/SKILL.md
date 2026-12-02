---
name: sa-build-rwkv
description: "Use when you need to train, serve, or inspect an RWKV recurrent language-model workflow."
---

# Build RWKV recurrent workflows

## Inputs and scope

Architecture generation, compatible checkpoint/tokenizer, precision strategy, and state lifetime policy. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Match model generation, runtime, tokenizer, and weight format; inspect the installed loading and state APIs.
2. Specify which requests or documents share recurrent state and where state must reset.
3. Compare chunked and unchunked processing of a short sequence with identical initial state.
4. Measure streaming generation and, if requested, tune with a version-matched training implementation rather than assuming an inference wrapper is a trainer.

## Checks and failure handling

- Verify that independent users or documents cannot inherit each other's state.
- Distinguish constant-size recurrent state from demonstrated long-range recall; test retrieval or task quality at increasing distances.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Version-matched workflow, state contract, chunk-equivalence check, and latency/quality measurements. Record the checks executed and their evidence.

## Resources

- [references/architecture-details.md](references/architecture-details.md)
- [Execution and evidence contract](references/research-contract.md)
- [references/rwkv7.md](references/rwkv7.md)
- [Supporting research guide](references/seed-guide.md)
- [references/state-management.md](references/state-management.md)
