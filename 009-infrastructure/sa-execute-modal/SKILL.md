---
name: sa-execute-modal
description: "Use when you need to package and run an authorized Modal research workload."
---

# Execute workloads on Modal

## Inputs and scope

Function/task, input/output sizes, accelerator needs, package versions, and resource ceiling. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Build a minimal pinned image and separate reproducible code from secrets and persistent data.
2. Specify GPU/CPU resources, concurrency, timeout, retry behavior, and output locations explicitly.
3. Run a small invocation to verify serialization, volume persistence, and model cache behavior.
4. Execute the bounded workload and capture job identities, results, resource use, and teardown requirements.

## Checks and failure handling

- Ensure retries cannot duplicate externally visible writes and explicitly commit/persist outputs as required by the installed runtime.
- Distinguish image build, cold start, and actual compute time in performance reports.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Image/function configuration, storage contract, small-run evidence, and job/resource report. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
