---
name: sa-audit-splits-leakage
description: "Use when you need to check independence and information flow across research data partitions."
---

# Audit splits and leakage

## Inputs and scope

Source groups, temporal/spatial structure, duplicate rules, preprocessing, and train/development/test roles. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the independent unit and intended generalization target.
2. Check exact/near duplicates and group/time overlap across partitions.
3. Trace fitting of normalization, vocabulary, feature selection, and imputation.
4. Freeze a split manifest and document unavoidable dependence.

5. Fit samplers, target-derived statistics and learned transformations only within training folds. For forecasts preserve origin, horizon and covariate availability; evaluate on the original held-out population.

6. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). For graph studies, distinguish message-passing and supervision edges, reverse links and future information. For streams, predict before learning with actual label delays; preserve ranking-query groups when comparing boosted models.

## Checks and failure handling

- Do not reshuffle protected test data to improve results.
- Similarity thresholds require domain review; passing a duplicate check does not prove independence.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Leakage audit, immutable split manifest, and remaining dependence risks. Record the checks executed and their evidence.

## Resources

- [Updated ML/GPU operation sources](references/source-excerpts.json)
- [Source-use record](references/source-use.json)

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
