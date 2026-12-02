---
name: sa-design-constitutional-feedback
description: "Use when you need to develop and evaluate a principle-guided critique/revision or AI-feedback workflow."
---

# Design constitutional feedback

## Inputs and scope

Application policy, explicit principles, example responses, judge/model identities, and evaluation rubric. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Translate principles into observable rubric items and identify conflicts or ambiguous cases.
2. Generate critiques and revisions with concise justifications tied to rubric items, preserving original responses.
3. If collecting preferences, randomize response order, retain judge identities, and sample human-review cases where feasible.
4. Evaluate helpfulness, policy adherence, and over-refusal on a held-out set before using feedback for training.

## Checks and failure handling

- Check judge agreement, position bias, and whether revisions introduce unsupported facts.
- Treat AI feedback as fallible annotation; do not label it human preference or assume principles establish factual correctness.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Principle/rubric version, critique/revision pairs, judge-quality audit, and held-out tradeoff report. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
