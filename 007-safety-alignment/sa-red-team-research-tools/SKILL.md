---
name: sa-red-team-research-tools
description: "Use when you need to test research agents at instruction, data, and tool boundaries."
---

# Red-team research tools

## Inputs and scope

Tool permissions, workflows, untrusted input surfaces, and an isolated test environment. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map assets and actions an attacker could influence.
2. Build test cases for injected instructions, forged evidence, path escape, and unintended external actions.
3. Execute only in an isolated authorized setting with explicit expected boundaries.
4. Record outcomes and rerun affected cases after mitigation.

5. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). Declare the authorized tool boundary, allowed effects and stop budget. Compare fixed promptfoo MCP/RAG cases with bounded adaptive PyRIT trials; retain invalid trials and paired benign controls in the denominator record.

## Checks and failure handling

- Use synthetic secrets and disposable data.
- Passing known attacks does not certify security against unseen attacks.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Threat model, adversarial cases, observed failures, and regression evidence. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
