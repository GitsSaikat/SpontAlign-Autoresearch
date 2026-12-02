---
name: sa-intervene-pyvene
description: "Use when you need to design and execute model-internal interventions with Pyvene."
---

# Intervene with Pyvene

## Inputs and scope

Base/source examples, target representations, intervention family, alignment rule, and outcome measure. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the causal hypothesis and choose the representation, layer, position, and intervention without inspecting final test outcomes.
2. Construct matched source/base inputs and controls that separate content transfer from generic disruption.
3. Apply version-matched intervention hooks, keeping the original model and baseline outputs available.
4. Measure intervention effects across held-out examples and report sensitivity to locations and alignment choices.

## Checks and failure handling

- Verify the intended tensor is changed and irrelevant positions are unchanged.
- Include no-op and random/shuffled-source controls; avoid attributing semantic meaning from a single activation patch.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Intervention configuration, matched inputs, control measurements, and effect estimates with scope limits. Record the checks executed and their evidence.

## Resources

- [references/README.md](references/README.md)
- [references/api.md](references/api.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/tutorials.md](references/tutorials.md)
