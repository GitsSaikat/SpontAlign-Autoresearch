---
name: sa-train-mixture-experts
description: "Use when you need to design or diagnose sparse mixture-of-experts training."
---

# Train mixture-of-experts models

## Inputs and scope

Expert/router architecture, top-k policy, capacity/drop behavior, parallelism, and training budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify routing probabilities, dispatch/combine operations, auxiliary losses, and overflow treatment.
2. Test a tiny deterministic batch to verify token-expert assignment and gradient flow.
3. Scale expert/data/tensor parallel groups with explicit load and communication monitoring.
4. Compare a matched baseline and evaluate quality, expert utilization, overflow, and actual inference resources.

## Checks and failure handling

- Distinguish total from active parameters and count router/communication overhead.
- Inspect collapsed or unused experts, dropped tokens, and distribution shifts; balanced load alone does not prove useful specialization.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Routing/parallelism specification, dispatch tests, utilization diagnostics, and quality/efficiency comparison. Record the checks executed and their evidence.

## Resources

- [references/architectures.md](references/architectures.md)
- [references/inference.md](references/inference.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/training.md](references/training.md)
