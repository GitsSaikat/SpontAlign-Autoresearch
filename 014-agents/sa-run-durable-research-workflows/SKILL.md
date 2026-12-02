---
name: sa-run-durable-research-workflows
description: "Use when you need to recover long research computations with Temporal workflows and replay."
---

# Run durable research workflows

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/agent-security-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the research state machine, immutable inputs, decision checkpoints and completion condition. Separate deterministic orchestration from Activities that perform I/O or computation.
2. Assign stable operation identities to external effects and persist results by identity. Reconcile an existing effect before retrying an Activity whose acknowledgement was lost.
3. Use documented Activity retry and timeout behavior for transient failures; bound scientific attempts and expenditure separately from Workflow lifetime.
4. Test Activities with fixtures and Workflows with the documented test environment. Inject worker restart, delayed completion, duplicate delivery and cancellation around each external effect.
5. Replay saved histories against candidate changes before rollout. Resume the recorded scientific plan, preserving completed observations and labeling amended hypotheses explicitly.

## Checks and failure handling

- Replay compatibility does not establish scientific correctness or exactly-once external effects. Make Activities idempotent or reconcile durable receipts; do not place random draws, clocks or model calls directly in deterministic orchestration.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, measured performance and independent scientific confirmation.

## Deliverable

A recoverable workflow, effect identities, replay results and a complete record of scientific attempts. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Study record](templates/study-record.json)
