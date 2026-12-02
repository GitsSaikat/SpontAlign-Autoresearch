---
name: sa-train-torchforge
description: "Use when you need to build or troubleshoot a TorchForge agentic RL or supervised training workflow."
---

# Train with TorchForge

## Inputs and scope

TorchForge revision, supported runtime, training objective, reward/data contracts, and resource allocation. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the installed configuration and component interfaces instead of assuming a particular nightly API.
2. Trace one sample through data preparation, generation, reward, loss, and optimizer update.
3. Validate termination, truncation, action/completion masks, and tool-result boundaries for agent trajectories.
4. Save and resume a short run; scale only after correctness checks and fixed-budget evaluation are in place.

## Checks and failure handling

- Check gradients reach the intended policy parameters and all reward components are finite and interpretable.
- Monitor entropy without treating collapse as success; evaluate agent task completion and tool failures independently.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Component wiring/configuration, sample trace, reward/mask tests, resume record, and task-level results. Record the checks executed and their evidence.

## Resources

- [references/api-reference.md](references/api-reference.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
