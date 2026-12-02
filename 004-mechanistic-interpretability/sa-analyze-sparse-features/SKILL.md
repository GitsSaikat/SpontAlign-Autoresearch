---
name: sa-analyze-sparse-features
description: "Use when you need to train or evaluate sparse autoencoders for model activation analysis."
---

# Analyze sparse features with SAELens

## Inputs and scope

Activation hook, model and SAE revisions, corpus split, sparsity objective, and feature-analysis question. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Match the SAE input width, hook location, activation normalization, and model revision before loading features.
2. Collect training and held-out activations with documented token sampling and storage precision.
3. Fit or load the SAE and measure reconstruction, sparsity, dead features, and downstream loss change jointly.
4. Inspect feature examples and test proposed interpretations on held-out inputs or controlled interventions.

## Checks and failure handling

- Check decoder/encoder scaling and whether reconstruction preserves task behavior.
- Report the sparsity-reconstruction tradeoff rather than a universal acceptable dead-feature threshold; activation examples do not prove monosemanticity.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

SAE/configuration identities, held-out reconstruction and behavioral metrics, feature examples, and interpretation caveats. Record the checks executed and their evidence.

## Resources

- [references/README.md](references/README.md)
- [references/api.md](references/api.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/tutorials.md](references/tutorials.md)
