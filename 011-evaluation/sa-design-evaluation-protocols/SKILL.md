---
name: sa-design-evaluation-protocols
description: "Use when you need to define evaluation that matches a research question and claim."
---

# Design evaluation protocols

## Inputs and scope

Claim, study type, units, comparisons, outcomes, and available evidence. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the target quantity or qualitative validity criterion and independent evaluation unit.
2. Choose appropriate baselines/contrasts and measures without conflating convenient proxies with the target.
3. Specify missing outcomes, exclusions, uncertainty/credibility checks, and multiplicity where applicable.
4. Freeze analysis and reporting criteria before final evidence collection.

5. Use independent trained runs for RL comparisons, rolling origins for forecasts and predictive checks for probabilistic models; freeze information sets, selection and protected confirmation before evaluation.

6. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). Declare dataset roles, independent units, task-level scorers and failure denominators before selecting an evaluation harness. Use progressive validation for delayed-label streams and independent coverage/efficiency assessment for conformal predictions.

## Checks and failure handling

- Use design-appropriate methods rather than universal significance thresholds.
- Separate exploratory analysis from prespecified confirmation.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Evaluation protocol, metric/rubric definitions, and interpretation/stopping rules. Record the checks executed and their evidence.

## Resources

- [Updated ML/GPU operation sources](references/source-excerpts.json)
- [Source-use record](references/source-use.json)

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
