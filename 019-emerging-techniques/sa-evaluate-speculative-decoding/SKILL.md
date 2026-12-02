---
name: sa-evaluate-speculative-decoding
description: "Use when you need to implement or benchmark draft-and-verify generation."
---

# Evaluate speculative decoding

## Inputs and scope

Draft/target models and tokenizers, sampling policy, supported runtime, workload, and exactness requirement. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Check tokenizer compatibility and the algorithm's acceptance/correction rule for greedy versus sampled generation.
2. Establish target-only quality and latency baselines.
3. Run short sequences with token-level acceptance logs and test distributional or deterministic equivalence as appropriate.
4. Benchmark accepted tokens per verification step across realistic lengths, batches, and draft sizes.

## Checks and failure handling

- Include draft overhead, verification, cache changes, and communication in timing.
- Do not claim exact target sampling when using a heuristic acceptance rule; high acceptance alone does not establish speedup.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Decoding configuration, acceptance/equivalence checks, and target-only versus speculative performance report. Record the checks executed and their evidence.

## Resources

- [references/lookahead.md](references/lookahead.md)
- [references/medusa.md](references/medusa.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
