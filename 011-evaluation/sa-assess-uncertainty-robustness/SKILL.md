---
name: sa-assess-uncertainty-robustness
description: "Use when you need to examine how conclusions depend on sampling and analytic choices."
---

# Assess uncertainty and robustness

## Inputs and scope

Raw outcomes, independent units, analysis assumptions, missingness, and plausible alternatives. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify sampling, measurement, model, and interpretation uncertainty relevant to the design.
2. Use suitable intervals, resampling, sensitivity analyses, triangulation, or proof checks.
3. Vary justified assumptions and report all planned alternatives.
4. Explain which conclusions persist, weaken, or remain unresolved.

5. Distinguish observation noise, latent uncertainty, Monte Carlo/numerical error and model discrepancy. Check predictive calibration and sensitivity to stated generative or covariance assumptions.

6. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). Separate conformalization from final testing; verify finite-sample quantiles and state the exchangeability assumptions behind marginal coverage. Evaluate anomaly thresholds across contamination and prevalence scenarios without treating scores as probabilities.

## Checks and failure handling

- Resample independent groups rather than correlated rows when applicable.
- Do not use post hoc sensitivity choices to manufacture certainty.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Uncertainty estimates, sensitivity matrix, and scoped conclusions. Record the checks executed and their evidence.

## Resources

- [Updated ML/GPU operation sources](references/source-excerpts.json)
- [Source-use record](references/source-use.json)

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
