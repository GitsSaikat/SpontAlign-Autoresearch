---
name: sa-evaluate-tuning-regressions
description: "Use when you need to assess gains and retained capabilities after adaptation."
---

# Evaluate tuning regressions

## Inputs and scope

Base/tuned model identities, tuning objective, independent tasks, and fixed inference policy. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze target-task and retained-capability evaluation suites.
2. Compare models with matched prompts, templates, decoding, and budgets.
3. Examine subgroup errors, calibration or abstention where relevant, and output-length changes.
4. Report improvements and regressions with uncertainty and resource costs.

5. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). Freeze promptfoo cases, provider identities and Python assertions before comparing revisions. Validate assertion semantics on known passing and failing fixtures, then inspect task-level regressions and paired outcome uncertainty.

## Checks and failure handling

- Keep model selection distinct from final testing.
- Do not hide a capability loss behind an aggregate score.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Paired predictions, task/slice results, and a gain-regression decision report. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
