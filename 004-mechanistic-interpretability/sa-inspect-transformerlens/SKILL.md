---
name: sa-inspect-transformerlens
description: "Use when you need to analyze transformer activations and controlled circuit hypotheses with TransformerLens."
---

# Inspect models with TransformerLens

## Inputs and scope

Supported model, tokenizer, prompts, target behavior, and activation sites. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Verify model conversion and tokenization preserve the reference model's outputs on a small prompt set.
2. Define the behavioral metric before collecting activations and cache only necessary hooks.
3. Compare clean/corrupted prompts with aligned tokens; patch or ablate selected components with a no-op control.
4. Aggregate effects over independent examples and distinguish exploratory site selection from confirmatory evaluation.

## Checks and failure handling

- Check hook names, residual-stream conventions, and normalization transformations.
- Test whether the proposed circuit is necessary or sufficient under the declared intervention; logit attribution alone is not causal proof.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Reference-equivalence check, hook configuration, intervention results, and a scoped circuit assessment. Record the checks executed and their evidence.

## Resources

- [references/README.md](references/README.md)
- [references/api.md](references/api.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/tutorials.md](references/tutorials.md)
