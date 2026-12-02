---
name: sa-write-systems-manuscripts
description: "Use when you need to draft or revise a systems paper with defensible design and evaluation."
---

# Write systems research manuscripts

## Inputs and scope

System implementation, design alternatives, workloads, hardware/software, measurements, and venue constraints. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the system problem and design constraints, separating implemented mechanisms from proposals.
2. Explain design choices and rejected alternatives with concrete tradeoffs.
3. Build an evaluation matrix covering baselines, ablations, scale, tail behavior, failures, and resource overhead where relevant.
4. Write results from reproducible measurements and verify current formatting/anonymity requirements for the chosen venue.

## Checks and failure handling

- Check load, warmup, caching, concurrency, hardware, and measurement boundaries are comparable.
- Avoid universal page blueprints and unsupported production/readiness claims; disclose limits of the tested workloads.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Systems manuscript, design/evaluation matrix, verified references, and artifact/measurement checklist. Record the checks executed and their evidence.

## Resources

- [references/checklist.md](references/checklist.md)
- [Execution and evidence contract](references/research-contract.md)
- [references/reviewer-guidelines.md](references/reviewer-guidelines.md)
- [references/section-blueprints.md](references/section-blueprints.md)
- [Supporting research guide](references/seed-guide.md)
- [references/systems-conferences.md](references/systems-conferences.md)
- [references/writing-patterns.md](references/writing-patterns.md)
- [Templates](templates/) — inspect only the relevant variant.
