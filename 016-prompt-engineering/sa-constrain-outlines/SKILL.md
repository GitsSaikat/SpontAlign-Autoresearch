---
name: sa-constrain-outlines
description: "Use when you need to use Outlines for typed, regex, choice, or grammar-constrained generation."
---

# Constrain generation with Outlines

## Inputs and scope

Supported backend/tokenizer, output language/schema, generation limits, and validation cases. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect supported constraint APIs for the installed release and choose the simplest output constraint.
2. Verify the tokenizer/backend can express the target language and define finite length/termination limits.
3. Generate a small set of valid and difficult edge cases and parse them with an independent validator.
4. Add semantic checks and explicit failure behavior for incomplete or unsupported outputs.

## Checks and failure handling

- Check escaping, numeric boundaries, enums, and empty values.
- Distinguish syntactic validity from factual correctness and report compilation/setup cost separately from generation latency.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Constraint specification, backend compatibility check, parser/semantic tests, and measured reliability. Record the checks executed and their evidence.

## Resources

- [references/backends.md](references/backends.md)
- [references/examples.md](references/examples.md)
- [references/json_generation.md](references/json_generation.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
