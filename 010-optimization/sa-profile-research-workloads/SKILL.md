---
name: sa-profile-research-workloads
description: "Use when you need to find measured compute, memory, or I/O bottlenecks."
---

# Profile research workloads

## Inputs and scope

Runnable workload, representative inputs, resource target, and measurement boundary. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Establish a warmed baseline with fixed inputs and repeated timings.
2. Profile CPU, accelerator, memory, I/O, and synchronization with minimal instrumentation.
3. Rank bottlenecks by measured contribution and change one cause.
4. Recheck correctness and compare under the same workload.

5. For GPU/compiled workloads, record compilation, warm-up, allocation, transfers and synchronized execution separately; compare the actual end-to-end workload on matched hardware and shapes.

6. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). Use a measured bottleneck and a numerical reference to select a Triton fusion or persistent-kernel hypothesis. Separate compilation and warm-up from synchronized timing and verify tails, strides and dtype before evaluating end-to-end benefit.

## Checks and failure handling

- Account for asynchronous device timing and compiler warmup.
- Do not optimize a synthetic microbenchmark when the actual workload differs materially.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Profile traces, bottleneck diagnosis, and verified before/after measurements. Record the checks executed and their evidence.

## Resources

- [Updated ML/GPU operation sources](references/source-excerpts.json)
- [Source-use record](references/source-use.json)

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
