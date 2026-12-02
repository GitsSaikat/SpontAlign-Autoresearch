# Documented task scope

Define the scientific decision, required evidence and a minimal input/output schema; keep observations, interpretations and proposed actions in separate fields. Build the smallest Agent with typed dependencies and function tools. Validate arguments and returned structures against the installed API and the retained definitions. Use TestModel or FunctionModel with Agent.override to exercise deterministic tool, dependency and output handling before paid model calls. Persist conversation state with explicit artifact identity and evidence references; bound requests, tokens, retries and tool effects independently. Compare task success, unsupported claims, evidence completeness and cost on frozen cases against a simpler scripted baseline; inspect adverse cases and test one mechanism-changing ablation.

Read complete retained units by source identity in `source-excerpts.json` before choosing API arguments. Match the installed package and component to the recorded pin; choose an explicitly defined operation and verify one small case before scale-up. Keep separately pinned components distinct.

## Available definitions

- `pydantic_ai:1`: docs/agent.md (definition).
- `pydantic_ai:4`: docs/tools.md (definition).
- `pydantic_ai:7`: docs/dependencies.md (definition).
- `pydantic_ai:8`: docs/output.md (definition).
- `pydantic_ai:13`: docs/testing.md (definition).
- `pydantic_ai:26`: docs/message-history.md (definition).
- `pydantic_ai:39`: docs/persistence.md (definition).

Report checks actually executed and preserve the evidence for failures, null effects and alternative explanations.
