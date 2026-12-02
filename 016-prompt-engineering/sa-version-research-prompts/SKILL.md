---
name: sa-version-research-prompts
description: "Use when you need to manage prompts as reproducible research inputs."
---

# Version research prompts

## Inputs and scope

Prompt templates, model/settings, variable schemas, examples, and evaluation tasks. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Separate instructions, variables, examples, and untrusted source content.
2. Version complete rendered prompts and generation settings with input IDs.
3. Test missing variables, delimiter collisions, long inputs, and conflicting source text.
4. Evaluate revisions on development cases and freeze a version for final testing.

5. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). Version the full rendered prompt, variables, test cases, provider settings and assertions together. Separate development examples from frozen regression and confirmation sets; compare changes against the exact prior prompt identity.

## Checks and failure handling

- Do not log sensitive rendered values into public artifacts.
- A prompt wording improvement needs task evidence, not subjective preference alone.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Prompt registry, rendering tests, revision history, and held-out evaluation. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
