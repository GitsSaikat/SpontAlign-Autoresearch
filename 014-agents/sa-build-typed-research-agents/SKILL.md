---
name: sa-build-typed-research-agents
description: "Use when you need to implement and evaluate typed research agents with Pydantic AI."
---

# Build typed research agents

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/agent-security-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the scientific decision, required evidence and a minimal input/output schema; keep observations, interpretations and proposed actions in separate fields.
2. Build the smallest Agent with typed dependencies and function tools. Validate arguments and returned structures against the installed API and the retained definitions.
3. Use TestModel or FunctionModel with Agent.override to exercise deterministic tool, dependency and output handling before paid model calls.
4. Persist conversation state with explicit artifact identity and evidence references; bound requests, tokens, retries and tool effects independently.
5. Compare task success, unsupported claims, evidence completeness and cost on frozen cases against a simpler scripted baseline; inspect adverse cases and test one mechanism-changing ablation.

## Checks and failure handling

- A valid Pydantic value establishes schema conformance, not truth. Verify cited observations independently; mock-model success establishes code behavior, not model capability.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, measured performance and independent scientific confirmation.

## Deliverable

A typed agent, deterministic fixtures, task evaluation and a traceable scientific decision record. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Study record](templates/study-record.json)
