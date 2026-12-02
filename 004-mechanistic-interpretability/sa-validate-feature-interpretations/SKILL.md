---
name: sa-validate-feature-interpretations
description: "Use when you need to test proposed meanings of activations or learned features."
---

# Validate feature interpretations

## Inputs and scope

Feature definition, example activations, proposed semantics, counterexamples, and held-out corpus. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Form a falsifiable interpretation from development examples.
2. Create positives, matched negatives, and counterexamples without selecting on final feature scores.
3. Evaluate feature selectivity and stability across contexts.
4. Add controlled interventions if a causal interpretation is sought.

## Checks and failure handling

- Account for multiple-feature search and cherry-picked examples.
- A readable top-activation list alone does not validate meaning.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Interpretation test set, selectivity results, counterexamples, and scoped conclusion. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
