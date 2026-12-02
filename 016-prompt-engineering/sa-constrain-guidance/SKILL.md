---
name: sa-constrain-guidance
description: "Use when you need to implement a grammar or structured generation workflow using Guidance."
---

# Constrain generation with Guidance

## Inputs and scope

Output grammar/schema, supported model/backend, field semantics, and malformed-input cases. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the smallest grammar that represents valid outputs and inspect backend constraint support.
2. Implement bounded generation with explicit stop/length controls and separate data from instructions.
3. Parse outputs and apply semantic checks beyond grammatical validity.
4. Test escaped text, Unicode, incomplete generations, and incompatible backend behavior.

## Checks and failure handling

- Check every accepted output satisfies both structure and domain constraints.
- Record unsupported grammar features and failure modes rather than silently falling back to unconstrained generation.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Grammar/program, parse and semantic validators, edge-case examples, and reliability/cost measurements. Record the checks executed and their evidence.

## Resources

- [references/backends.md](references/backends.md)
- [references/constraints.md](references/constraints.md)
- [references/examples.md](references/examples.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
