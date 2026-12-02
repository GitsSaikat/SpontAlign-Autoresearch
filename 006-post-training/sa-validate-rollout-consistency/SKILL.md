---
name: sa-validate-rollout-consistency
description: "Use when you need to check training-policy and rollout agreement in online learning."
---

# Validate rollout consistency

## Inputs and scope

Actor/rollout models, tokenizer, precision, sampling, masks, and weight-update protocol. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Compare identical prompts and token IDs across actor and rollout workers.
2. Recompute token log probabilities under a declared common policy.
3. Inspect stop/truncation masks and policy-version lag.
4. Test weight refresh and restart on a tiny rollout set.

5. Check termination versus truncation, final observations across autoreset, trajectory dimensions, recurrent reset masks and collector-policy versions before interpreting value targets or returns.

## Checks and failure handling

- Use precision-appropriate tolerances and distinguish stochastic sampling from implementation mismatch.
- Record stale or invalid samples explicitly.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Consistency metrics, policy-version trace, and blocking discrepancies. Record the checks executed and their evidence.

## Resources

- [Updated ML/GPU operation sources](references/source-excerpts.json)
- [Source-use record](references/source-use.json)

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
