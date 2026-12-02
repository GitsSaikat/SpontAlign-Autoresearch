---
name: sa-record-research-provenance
description: "Use when you need to capture decisions, runs, claims, and unresolved work across research sessions."
---

# Record research provenance

## Inputs and scope

Current state/artifact, actual session actions, source logs, and existing stable IDs. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Read current IDs and records before adding events, using short checkpoints during long work and an end-of-session reconciliation.
2. Record what actually happened with timestamps, actor/origin, source artifacts, and success/failure state.
3. Distinguish user decisions, AI proposals, executed actions, and later corrections without upgrading provenance.
4. Append corrections or supersession links, reconcile run outputs, and record a precise next action or pause reason.

## Checks and failure handling

- Do not reconstruct unseen conversation history or mark suggestions as completed experiments.
- Detect duplicate events on resume and preserve rejected approaches and negative evidence instead of rewriting history.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Updated event/provenance records, reconciled state, session handoff, and unresolved discrepancies. Record the checks executed and their evidence.

## Resources

- [references/event-taxonomy.md](references/event-taxonomy.md)
- [references/provenance-tags.md](references/provenance-tags.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/session-protocol.md](references/session-protocol.md)
